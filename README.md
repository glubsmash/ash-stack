# Ash Stack

Ash Stack provides small skills for shaping work. Each skill is short and can be used alone. Ask for `$ash-stack:ash-stack` (or `$ash-stack-games:ash-stack-games`) to pick a workflow.

| Plugin | Skills |
|---|---|
| `ash-stack` (core) | Baton Pass, Beat Planner, Oops Log, Tripwire Maker, Evidence Mapper, Gap Finder, Impact Mapper, Human Mode, Journey Verifier, Workflow Reset, Intent Log, Interrogate, In My Words, What Am I Saying, Ashlop, Illustrate, Picture It, Mum Mode, Spring Clean, Recipe Book, Create Recipe, Clip Proof, Teach Back |
| `ash-stack-games` | Scene Check, Derive Rules, Domain Contract, Apply Rules, Test Scenario, Test Lock, Test Environment |

[Project Tree](plugins/ash-stack-project-tree/README.md) is an optional plugin for mapping project branches and preparing chat handoffs.

The `recipe-book` skill holds saved paths through several skills for a known workflow. It has 12 recipes (Close and Harden, Orient, Merge Readiness, Scoped Change, Decision Batch, Explain, Pre-Merge Review, Handoff, Issue for Next Worker, Design Refinement, Domain Design, and Games Verify). Domain Design and Games Verify need `ash-stack-games`. Agents check it when a task looks like a known workflow. Use `create-recipe` to write a new one.

Use [Domain Design](plugins/ash-stack/skills/recipe-book/recipes/domain-design.md) to turn a game design document into approved rules, state ownership, and planned checks.

Skills follow the [style note](plugins/ash-stack/STYLE.md): simplified technical English and about 250 words or fewer. Parked ideas are in [BACKLOG.md](BACKLOG.md).

Install from GitHub in Codex:

```sh
codex plugin marketplace add glubsmash/ash-stack
codex plugin add ash-stack@ash-stack
codex plugin add ash-stack-games@ash-stack
```

For local development, use an absolute path to this directory as the marketplace source instead. Refresh the marketplace after source changes, and start a new chat to check discovery. Avoid keeping the same standalone skills enabled alongside the plugins: duplicate copies can lead to ambiguous selection.

[Correction workflow](plugins/ash-stack/tools/README.md) describes local capture, reviewed project records, and opt-in checks.
