#!/usr/bin/env python3
"""Opt-in Codex correction candidates; never store the prompt."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from ash_stack import read_json, write_new

# Signals are deliberately limited: a match is a candidate, not a verdict.
CUES = re.compile(
    r"\b(?:that(?:'s| is) not what i (?:meant|asked)|"
    r"(?:you|you've|you have) misunderstood|"
    r"i (?:actually )?meant\b|"
    r"i (?:asked|told) you to\b|"
    r"(?:no|wrong),? (?:i (?:asked|wanted|meant)|you (?:should|were supposed to))\b|"
    r"you (?:were supposed to|should have)\b|"
    r"you (?:made|keep making|repeated) (?:the same |a )?(?:mistake|error)\b)", re.I)


def repository(cwd):
    root = subprocess.check_output(['git', '-C', cwd, 'rev-parse', '--show-toplevel'],
                                   text=True, stderr=subprocess.DEVNULL).strip()
    common = subprocess.check_output(['git', '-C', cwd, 'rev-parse', '--path-format=absolute',
                                      '--git-common-dir'], text=True, stderr=subprocess.DEVNULL).strip()
    return Path(root), Path(common) / 'ash-stack'


def pending(directory, session=None, turn=None):
    for path in sorted(directory.glob('*.json')):
        data = read_json(path)
        if (directory / 'decisions' / path.name).exists():
            continue
        if session is not None and data['session_id'] != session:
            continue
        if turn is not None and data['turn_id'] != turn:
            continue
        yield data


def hook(event):
    try:
        root, store = repository(event['cwd'])
    except subprocess.CalledProcessError:
        return {}
    config_path = root / '.ash-stack' / 'oops-hooks.json'
    if not config_path.exists():
        return {}
    config = read_json(config_path)
    if config.get('enabled') is not True or not isinstance(config.get('work_item'), str) or not config['work_item'].strip():
        return {}
    session, turn = event['session_id'], event['turn_id']
    directory = store / 'candidates'
    name = event['hook_event_name']
    if name == 'UserPromptSubmit':
        if CUES.search(event.get('prompt', '')):
            candidate_id = hashlib.sha256(f'{session}\0{turn}'.encode()).hexdigest()
            candidate = {'id': candidate_id, 'session_id': session, 'turn_id': turn,
                         'work_item': config['work_item'], 'source': 'possible_user_correction'}
            try:
                write_new(directory / (candidate_id + '.json'), candidate)
            except FileExistsError:
                pass
        outstanding = list(pending(directory, session))
        if outstanding:
            ids = ', '.join(f"{item['id']} (work item: {item['work_item']})" for item in outstanding)
            script = Path(__file__).resolve()
            context = (f'Oops Log has pending correction candidates: {ids}. '
                       f'For each, use Oops Log to classify it using the conversation. '
                       f'If it is a correction, capture an event for its work item, then run '
                       f'python3 "{script}" resolve ID recorded EVENT_ID. '
                       f'Otherwise run python3 "{script}" resolve ID dismissed. '
                       'Leave unclear candidates pending. Candidates contain no prompt text.')
            return {'hookSpecificOutput': {'hookEventName': name, 'additionalContext': context}}
    elif name == 'Stop' and not event.get('stop_hook_active', False):
        outstanding = list(pending(directory, session, turn))
        if outstanding:
            return {'decision': 'block', 'reason':
                    'Review the pending Oops Log candidate for this turn. Record or dismiss it if '
                    'the context is clear; otherwise leave it pending and explain the limit.'}
    return {}


def resolve(args):
    if len(args) not in (2, 3) or args[1] not in ('recorded', 'dismissed'):
        raise ValueError('usage: resolve ID recorded EVENT_ID | resolve ID dismissed')
    candidate_id, decision = args[:2]
    if not re.fullmatch(r'[0-9a-f]{64}', candidate_id):
        raise ValueError('invalid candidate ID')
    if (decision == 'recorded') != (len(args) == 3):
        raise ValueError('recorded requires an event ID; dismissed does not')
    _, store = repository('.')
    candidate = read_json(store / 'candidates' / (candidate_id + '.json'))
    result = {'candidate_id': candidate_id, 'decision': decision}
    if decision == 'recorded':
        event_id = args[2]
        if not re.fullmatch(r'[0-9a-f]{32}', event_id):
            raise ValueError('invalid event ID')
        correction = read_json(store / 'corrections' / (event_id + '.json'))
        if correction['work_item'] != candidate['work_item']:
            raise ValueError('event belongs to a different work item')
        result['event_id'] = event_id
    write_new(store / 'candidates' / 'decisions' / (candidate_id + '.json'), result)
    print(json.dumps(result))


def list_candidates(work_item):
    _, store = repository('.')
    for item in pending(store / 'candidates'):
        if item['work_item'] == work_item:
            print(json.dumps(item))


def main():
    try:
        if len(sys.argv) > 1:
            if sys.argv[1] == 'resolve':
                resolve(sys.argv[2:])
            elif sys.argv[1] == 'list' and len(sys.argv) == 3:
                list_candidates(sys.argv[2])
            else:
                raise ValueError('usage: list WORK_ITEM | resolve ID recorded EVENT_ID | resolve ID dismissed')
        else:
            print(json.dumps(hook(json.load(sys.stdin))))
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        # Surface failures instead of silently claiming capture worked.
        print(f'Oops Log hook: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
