# Ash Stack

Two plugins of small, cross-domain skills. Each skill is short and can be used alone. Ask for `$ash-stack:ash-stack` (or `$ash-stack-games:ash-stack-games`) to pick a workflow.

| Plugin | Skills |
|---|---|
| `ash-stack` (core) | Baton Pass, Beat Planner, Evidence Mapper, Gap Finder, Impact Mapper, Journey Verifier, Workflow Reset, Intent Log, Interrogate, Ashlop, Illustrate, Picture It, What Am I Saying |
| `ash-stack-games` | Derive Rules, Apply Rules, Test Scenario, Test Lock, Test Environment |

Skills follow the [style note](plugins/ash-stack/STYLE.md): simplified technical English and about 250 words or fewer. Parked ideas are in [BACKLOG.md](BACKLOG.md).

Install from GitHub in Codex:

```sh
codex plugin marketplace add glubsmash/ash-stack
codex plugin add ash-stack@ash-stack
codex plugin add ash-stack-games@ash-stack
```

For local development, use an absolute path to this directory as the marketplace source instead. Refresh the marketplace after source changes, and start a new chat to check discovery. Avoid keeping the same standalone skills enabled alongside the plugins: duplicate copies can lead to ambiguous selection.
