"""Project Tree data and transactions, shared by the viewer and the CLI."""

import hashlib
import json
import math
import os
import tempfile
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

import fcntl

MAP_PATH = Path(".ash-stack/project-tree.json")
TYPES = ("Project", "Area", "Idea", "Direction", "Plan", "Proposal", "Question", "Decision", "Task")
STATUSES = ("Exploring", "Open", "Ready", "In progress", "Blocked", "Done", "Parked")
EDITABLE = {"title", "type", "status", "summary", "detail", "links"}


class Conflict(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ValueError(message)


def point(value):
    return isinstance(value, dict) and all(
        type(value.get(axis)) in (int, float) and -math.inf < value[axis] < math.inf
        for axis in ("x", "y")
    )


def index(document):
    return {node["id"]: node for node in document["nodes"]}


def validate(document):
    require(isinstance(document, dict) and document.get("version") == 1, "Expected Project Tree version 1.")
    require(isinstance(document.get("description"), str), "The project description must be text.")
    nodes = document.get("nodes")
    require(isinstance(nodes, list) and nodes, "The map needs a project root.")
    ids = set()
    for node in nodes:
        require(isinstance(node, dict), "Each node must be an object.")
        node_id = node.get("id")
        require(isinstance(node_id, str) and node_id.strip() and node_id not in ids, "Each node needs a unique ID.")
        ids.add(node_id)
        require("parent" in node and (node["parent"] is None or isinstance(node["parent"], str)), "Each node needs a parent or null.")
        require(all(isinstance(node.get(key), str) for key in ("title", "summary", "detail")), "Node text fields must be text.")
        require(node["title"].strip(), "A node title is required.")
        require(node.get("type") in TYPES and node.get("status") in STATUSES, "Use a supported node type and status.")
        require((node["type"] == "Project") == (node["parent"] is None), "Only the root can be a Project.")
        require("position" not in node or point(node["position"]), "A position needs finite x and y coordinates.")
        links = node.get("links")
        require(isinstance(links, list) and all(
            isinstance(link, dict) and link.get("kind") in ("source", "conversation")
            and isinstance(link.get("target"), str) and link["target"].strip()
            for link in links
        ), "Use source or conversation links with a target.")
    roots = [node["id"] for node in nodes if node["parent"] is None]
    require(len(roots) == 1, "The map must have exactly one root.")
    children = {node_id: [] for node_id in ids}
    for node in nodes:
        parent = node["parent"]
        if parent is not None:
            require(parent in ids, f"Missing parent for {node['id']}.")
            children[parent].append(node["id"])
    visited = 0
    pending = roots
    while pending:
        visited += 1
        pending.extend(children[pending.pop()])
    require(visited == len(nodes), "Every node must connect to the root without cycles.")
    history = document.get("history")
    require(isinstance(history, list) and all(
        isinstance(entry, dict) and all(isinstance(entry.get(key), str) for key in ("at", "node", "message"))
        and entry["node"] in ids for entry in history
    ), "Invalid map history.")
    undo = document.get("layoutUndo", {})
    require(isinstance(undo, dict) and all(key in ids and point(value) for key, value in undo.items()),
            "Invalid saved layout.")
    return document


def new_map(title, description):
    return validate({
        "version": 1, "description": description, "history": [],
        "nodes": [{
            "id": "project", "parent": None, "title": title, "type": "Project",
            "status": "Exploring", "summary": "", "detail": "", "links": [],
        }],
    })


def import_map(source):
    require(isinstance(source, dict), "Expected a map object.")
    if "version" not in source and "project" in source:
        del source["project"]  # The root title is the project name.
        source["version"] = 1
        source.setdefault("description", "")
        source.setdefault("history", [])
        for node in source["nodes"]:
            node["links"] = [
                {"kind": "source", "target": link} for link in node.get("links", [])
            ]
    return validate(source)


def read(path):
    raw = path.read_bytes()
    return validate(json.loads(raw)), hashlib.sha256(raw).hexdigest()


@contextmanager
def lock(path):
    # The local CLI and viewer coordinate per map. Keep the lock out of project files.
    key = hashlib.sha256(os.fsencode(path.resolve())).hexdigest()
    folder = Path("/tmp") / f"ash-stack-project-tree-{os.getuid()}"
    folder.mkdir(mode=0o700, exist_ok=True)
    with (folder / key).open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def write(path, document):
    raw = (json.dumps(document, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".project-tree-", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(raw)
        if path.exists():
            temporary.chmod(path.stat().st_mode & 0o777)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return hashlib.sha256(raw).hexdigest()


def initialize(path, document):
    with lock(path):
        require(not path.exists(), f"A map already exists at {path}.")
        path.parent.mkdir(parents=True, exist_ok=True)
        return write(path, document)


def record(document, node_id, message):
    document["history"].insert(0, {
        "at": datetime.now(timezone.utc).isoformat(),
        "node": node_id,
        "message": message,
    })


def apply(document, action, command):
    nodes = index(document)
    node_id = command.get("id")
    if action in ("add", "edit"):
        fields = command.get("fields")
        require(isinstance(fields, dict) and fields.keys() <= EDITABLE, "Supply only editable node fields.")
        if action == "add":
            require(node_id in nodes, "Choose an existing parent.")
            node = {
                "id": str(uuid.uuid4()), "parent": node_id, "title": "", "type": "Idea",
                "status": "Open", "summary": "", "detail": "", "links": [], **fields,
            }
            if "position" in command:
                node["position"] = command["position"]
            document["nodes"].append(node)
            record(document, node["id"], f"Added {node['title']} under {nodes[node_id]['title']}")
            return node["id"]
        require(node_id in nodes, "Choose an existing node.")
        node = nodes[node_id]
        changes = [key for key, value in fields.items() if value != node[key]]
        if changes:
            labels = [
                f"{node[key]} → {fields[key]}" if key in ("type", "status") else key
                for key in changes
            ]
            node.update(fields)
            record(document, node_id, f"Updated {node['title']} ({', '.join(labels)})")
    elif action == "move":
        require(node_id in nodes and point(command.get("position")), "Choose a node and a valid position.")
        nodes[node_id]["position"] = command["position"]
    elif action == "tidy":
        positions = command.get("positions")
        before = command.get("before")
        for layout in (positions, before):
            require(isinstance(layout, dict) and layout.keys() == nodes.keys()
                    and all(map(point, layout.values())), "Tidy needs positions for every node.")
        document["layoutUndo"] = before
        for node_id, position in positions.items():
            nodes[node_id]["position"] = position
    elif action == "undo-tidy":
        require("layoutUndo" in document, "There is no saved tidy to undo.")
        for node_id, position in document.pop("layoutUndo").items():
            nodes[node_id]["position"] = position
    else:
        raise ValueError("Unknown map action.")
    return node_id


def change(path, revision, action, command):
    with lock(path):
        document, current = read(path)
        if revision != current:
            raise Conflict("The map changed. Reload it, review the current branch, and retry.")
        if not isinstance(command.get("id"), (str, type(None))):
            raise ValueError("The node ID must be text.")
        node_id = apply(document, action, command)
        revision = write(path, validate(document))
    return document, revision, node_id


def branch(document, node_id):
    nodes = index(document)
    require(node_id in nodes, f"Unknown branch ID {node_id}. Run inspect to see branch IDs.")
    path = []
    node = nodes[node_id]
    while node:
        path.append(node)
        node = nodes.get(node["parent"])
    return list(reversed(path))
