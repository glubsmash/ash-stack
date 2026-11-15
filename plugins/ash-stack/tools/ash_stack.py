#!/usr/bin/env python3
"""Local correction capture and opt-in, versioned deterministic checks."""
import argparse
import glob
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone


def require(data, fields):
    for field in fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f'{field} must be a nonempty string')


def read_json(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    # Publish only complete files; readers never see a partially written event.
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.pending-')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write('\n')
        os.link(temporary, path)
    finally:
        os.unlink(temporary)


def capture(args):
    data = json.load(sys.stdin)
    require(data, ['work_item', 'type', 'source', 'assumption', 'requirement',
                   'failure', 'resolution', 'status', 'evidence'])
    if data['status'] not in ('open', 'resolved'):
        raise ValueError('status must be open or resolved')
    common = subprocess.check_output(['git', 'rev-parse', '--path-format=absolute',
                                      '--git-common-dir'], text=True).strip()
    event_id = uuid.uuid4().hex
    event = {**data, 'id': event_id, 'captured_at': datetime.now(timezone.utc).isoformat()}
    path = Path(common) / 'ash-stack' / 'corrections' / (event_id + '.json')
    write_new(path, event)
    print(path)


def list_events(args):
    common = subprocess.check_output(['git', 'rev-parse', '--path-format=absolute',
                                      '--git-common-dir'], text=True).strip()
    directory = Path(common) / 'ash-stack' / 'corrections'
    for path in sorted(directory.glob('*.json')):
        data = read_json(path)
        if data['work_item'] == args.work_item:
            print(json.dumps(data, ensure_ascii=False))


def publish(args):
    data = read_json(args.reviewed_file)
    require(data, ['work_item', 'type', 'source', 'assumption', 'requirement',
                   'failure', 'resolution', 'status', 'evidence', 'reviewed_by'])
    if data['status'] not in ('open', 'resolved'):
        raise ValueError('status must be open or resolved')
    # Publication uses an explicitly prepared, reviewed file, never the raw event.
    event_id = uuid.uuid4().hex
    data['id'] = event_id
    write_new(Path('.ash-stack/corrections') / (event_id + '.json'), data)
    print(f'.ash-stack/corrections/{event_id}.json')


def has_literal(path, literal):
    return literal in path.read_text(encoding='utf-8')


def check(args):
    config_path = Path(args.config)
    config = read_json(config_path)
    if config.get('version') != 1 or not isinstance(config.get('checks'), list) or not config['checks']:
        raise ValueError('config needs version 1 and a nonempty checks list')
    root = config_path.resolve().parent.parent
    failures = []
    ids = set()
    for rule in config['checks']:
        require(rule, ['id', 'mechanism', 'literal', 'broken_fixture', 'valid_fixture'])
        if rule['id'] in ids:
            raise ValueError('duplicate check id: ' + rule['id'])
        ids.add(rule['id'])
        if rule['mechanism'] != 'forbid-literal@1':
            raise ValueError('unknown mechanism: ' + rule['mechanism'])
        patterns = rule.get('paths')
        if not isinstance(patterns, list) or not patterns or not all(isinstance(p, str) and p for p in patterns):
            raise ValueError('paths must be a nonempty list of globs')
        broken, valid = (root / rule[k] for k in ('broken_fixture', 'valid_fixture'))
        if not has_literal(broken, rule['literal']) or has_literal(valid, rule['literal']):
            failures.append(f"{rule['id']}: fixture proof failed")
            continue
        matches = set()
        for pattern in patterns:
            matches.update(Path(p) for p in glob.glob(str(root / pattern), recursive=True) if Path(p).is_file())
        if not matches:
            failures.append(f"{rule['id']}: no files matched")
        for path in sorted(matches):
            if has_literal(path, rule['literal']):
                failures.append(f"{rule['id']}: forbidden literal in {path.relative_to(root)}")
    if failures:
        print('\n'.join(failures), file=sys.stderr)
        return 1
    print(f"Passed {len(config['checks'])} checks, including fixture proof")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('capture', help='read a raw event JSON object from stdin').set_defaults(run=capture)
    p = sub.add_parser('list', help='list local events for an exact work item')
    p.add_argument('work_item')
    p.set_defaults(run=list_events)
    p = sub.add_parser('publish', help='publish a separately reviewed JSON record')
    p.add_argument('reviewed_file')
    p.set_defaults(run=publish)
    p = sub.add_parser('check', help='run explicitly configured checks and fixture proofs')
    p.add_argument('--config', default='.ash-stack/guardrails.json')
    p.set_defaults(run=check)
    args = parser.parse_args()
    try:
        return args.run(args) or 0
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f'ash-stack: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
