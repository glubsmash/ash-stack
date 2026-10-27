# Ash Stack

Seven cross-domain skills, packaged as one plugin. Each skill can be selected independently; ask for `$ash-stack:ash-stack` to choose a suitable workflow. The router and individual skills are in `skills/`.

Install from GitHub in Codex:

```sh
codex plugin marketplace add glubsmash/ash-stack
codex plugin add ash-stack@ash-stack
```

For local development, use an absolute path to this directory as the marketplace source instead. Refresh the marketplace after source changes, and start a new chat to check discovery. Avoid keeping the same standalone skills enabled alongside the plugin: duplicate copies can lead to ambiguous selection.
