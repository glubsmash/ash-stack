#!/usr/bin/env python3
"""Initialize, inspect, edit or open a project map."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from tree import MAP_PATH, branch, change, import_map, initialize, new_map, read


def project_root():
    try:
        git = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    except FileNotFoundError:
        return Path.cwd()
    return Path(git.stdout.strip()) if git.returncode == 0 else Path.cwd()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, help="Project root (defaults to the Git root or current directory)")
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create a map without overwriting an existing map")
    init.add_argument("--title")
    init.add_argument("--description", default="")
    init.add_argument("--from", dest="source", type=Path, help="Import a copy of an existing map or prototype map.json")
    inspect = commands.add_parser("inspect", help="List branches, or print one branch with its path and direct children")
    inspect.add_argument("id", nargs="?")
    for name, help_text in (("add", "Add to a parent branch"), ("edit", "Update only the supplied fields")):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("id", help="Parent ID for add, node ID for edit")
        command.add_argument("--revision", required=True, help="Use the revision from the reviewed map")
        command.add_argument("fields", help="JSON object of node fields, or - to read it from standard input")
    serve = commands.add_parser("serve", help="Run the local browser viewer")
    serve.add_argument("--port", default=8765, type=int, help="Loopback port (default: 8765, use 0 to choose a free port)")
    serve.add_argument("--open", action="store_true", help="Open the viewer in the default browser")
    args = parser.parse_args()
    root = (args.project or project_root()).resolve()
    path = root / MAP_PATH
    try:
        if not root.is_dir():
            raise ValueError(f"Project directory does not exist: {root}")
        if args.command == "init":
            document = import_map(json.loads(args.source.read_text(encoding="utf-8"))) if args.source else (
                new_map(args.title or root.name, args.description)
            )
            initialize(path, document)
            print(path)
        elif args.command == "inspect":
            document, revision = read(path)
            result = {"map": str(path), "revision": revision, "description": document["description"]}
            if args.id:
                result.update(path=branch(document, args.id),
                              children=[node for node in document["nodes"] if node["parent"] == args.id])
            else:
                result["branches"] = [
                    {key: node[key] for key in ("id", "parent", "title", "type", "status")}
                    for node in document["nodes"]
                ]
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command == "serve":
            from viewer import run
            run(path, args.port, args.open)
        else:
            fields = json.load(sys.stdin) if args.fields == "-" else json.loads(args.fields)
            _, revision, node_id = change(path, args.revision, args.command, {"id": args.id, "fields": fields})
            print(json.dumps({"id": node_id, "revision": revision}))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Project Tree: {error}\n")


if __name__ == "__main__":
    main()
