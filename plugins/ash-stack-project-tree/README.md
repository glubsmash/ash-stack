# Project Tree

Project Tree is an optional ash-stack plugin. Its browser viewer and CLI use the same project map. The agent skill adds branch context to Orient and Baton Pass when those workflows are in use.

## Install and opt in

Add the [ash-stack marketplace](../../README.md) in Codex, then install the optional plugin.

```sh
codex plugin add ash-stack-project-tree@ash-stack
```

Use a checkout of ash-stack or the installed plugin directory for the viewer. Set `TREE` to the absolute path to this plugin's `tools/project_tree.py`. The launcher uses Python 3.9 or later on macOS or Linux and a modern browser. Run these commands from the target project.

```sh
python3 "$TREE" init --title "Your project" --description "What this project is for"
python3 "$TREE" serve --open
```

To bring a map from the prototype, use `init --from /path/to/map.json`. This copies the tree, notes, history, and placements. `init` creates the project map only if it is absent. Use `--project /path/to/project` before the subcommand to choose a project explicitly. The server prints its loopback URL. Use `serve --port 0` if the default port is in use. Stop it with Ctrl-C.

The ash-stack router picks up the installed skill when relevant work has a project map. For discovery outside the router, add this optional line to the target project's root `AGENTS.md`.

> For project orientation, branch handoffs, or meaningful project outcomes, use the installed Project Tree skill and find the map at `.ash-stack/project-tree.json`.

Agents can also invoke `$ash-stack-project-tree:project-tree` directly. Uninstall with `codex plugin remove ash-stack-project-tree@ash-stack` and remove the optional instruction to opt out. The map remains readable as JSON. The core and games plugins install and run independently.

## Use the map

- Drag the canvas to pan and use the wheel or zoom buttons to zoom. **Fit** shows the visible tree. **Focus** centers the selected branch at a readable scale.
- Select a node for the tool rail and inline prompt. The rail adds a connected branch, changes its type, or opens the prompt editor. Double-click opens the node editor. **Edit node** in Branch details works with the keyboard.
- **Tidy** arranges the full tree and saves the prior placement for **Undo tidy**. Both actions preserve parent links. **Current** keeps active branches and their ancestor paths visible. **All branches** includes completed and parked branches. **History** shows node changes made through the viewer or CLI. Use Git history for direct file edits and older versions.
- Add web URLs or project-relative source paths in the node editor. A conversation can be linked from any number of nodes. Use a chat URL when one is available. For a local Codex session, enter `codex:<session UUID>` and run the displayed `codex resume` command in the CLI that has that session. Web links open their destination. The viewer does not open local Codex sessions or verify chat access.
- **Copy prompt** uses the default context. **Review** opens the context choices and editable draft. Paste the prompt into a new session with project access. Review the included absolute path and context before sharing. The project-relative path and branch ID work across checkouts that share the map.

## Read and update from a session

`inspect` lists branch IDs and the current revision. `inspect ID` adds the path, branch details, and direct children. Agents can propose a concrete node change and cite the relevant source. Apply approved changes with the revision from the map you reviewed.

```sh
python3 "$TREE" inspect
python3 "$TREE" inspect project
python3 "$TREE" add project --revision "$REVISION" '{"title":"Search","type":"Area","summary":"How people find their work."}'
python3 "$TREE" edit "$NODE_ID" --revision "$REVISION" - <<'JSON'
{"status":"Done","detail":"Verified in the browser.","links":[{"kind":"source","target":"docs/search-check.md"}]}
JSON
```

An edit changes the supplied fields. If you pass `links`, include the full reviewed list. **Reload** shows updates saved by another session. A stale save is rejected. Review the current branch before retrying. CLI and viewer writes use the same local lock and atomic replacement. Use these tools for coordinated edits. Coordinate direct file edits and merges separately.

## Storage

The map holds the tree, recorded statuses, sources, conversation references, placement, and node history. Anyone who receives the file can read that content. Keep private conversation references and sensitive notes out of a shared map.

- **Share through Git.** Track `.ash-stack/project-tree.json`. Commit and push map changes on your working branch, then pull that branch on the other machine. The hidden directory is eligible for tracking. Keep `.ash/` covered by your existing ignore rule.
- **Keep the map out of Git.** Add `/.ash-stack/project-tree.json` to `.git/info/exclude` in each clone while the map is untracked. Transfer the map through your approved private storage and put it at the same project-relative path on each machine. Use the latest copy before editing. Project Tree reads the local file on each machine.

Prompt drafts, selection, and the viewport stay in the browser tab. Appearance and the Details panel state are remembered for the viewer URL. Project Tree does not use the uncommitted `.ash/` directory reserved by Intent Log and Baton Pass.
