# Ash Stack

Ash Stack provides small skills for shaping work. Each skill is short and can be used alone. Ask for `$ash-stack:ash-stack` (or `$ash-stack-games:ash-stack-games`) to pick a workflow.

| Plugin | Skills |
|---|---|
| `ash-stack` (core) | Baton Pass, Beat Planner, Gatekeeper, Spec Builder, Previs, Thumbnails, Paper Prototype, Oops Log, Tripwire Maker, Evidence Mapper, Gap Finder, Touch Plan, Impact Mapper, Human Mode, Persona Test, Journey Verifier, Big Picture, Workflow Reset, Intent Log, Interrogate, Council, Deep Council, Council Audit, In My Words, What Am I Saying, Ashlop, Illustrate, Picture It, Mum Mode, Spring Clean, Recipe Book, Create Recipe, Clip Proof, Teach Back, Problem Lab |
| `ash-stack-games` | Scene Check, Derive Rules, Domain Contract, Apply Rules, Test Scenario, Test Lock, Test Environment, Asset Touch |

The `recipe-book` skill holds saved paths through several skills for a known workflow. It has 21 recipes (Close and Harden, Orient, Merge Readiness, Scoped Change, Authored Change, Idea Pitch, Prototype Loop, Decision Batch, Explain, Pre-Merge Review, Handoff, Issue for Next Worker, Design Refinement, Domain Design, Games Verify, Experience Review, Proposal Pressure Test, Design Bake-Off, Learning Journey, Assumption Audit, and Feedback Diagnosis). Domain Design and Games Verify need `ash-stack-games`. Agents check it when a task looks like a known workflow. Use `create-recipe` to write a new one.

Use [Domain Design](plugins/ash-stack/skills/recipe-book/recipes/domain-design.md) to turn a game design document into approved rules, state ownership, and planned checks.

Use [Persona Test](plugins/ash-stack/skills/persona-test/SKILL.md) to simulate a first encounter with a fresh participant. It requires a runtime that can omit parent history. Try `$ash-stack:persona-test Give a first-time customer the booking page and see what they do next.`

Use [Paper Prototype](plugins/ash-stack/skills/paper-prototype/SKILL.md) to try an idea before any code. Try `$ash-stack:paper-prototype Let me try the booking flow before we build it.`

Use [Council](plugins/ash-stack/skills/council/SKILL.md) to improve work until blind judges from three providers agree it meets your bar. It needs a runtime that can start agents from other providers. The method follows Theo Browne's [council](https://github.com/t3dotgg/tstack) and hill climb. Try `$ash-stack:council Get this landing page to a 9.`

Use [Deep Council](plugins/ash-stack/skills/deep-council/SKILL.md) to keep approvals across revisions and audit the review. Try `$ash-stack:deep-council Compare these sketches and improve the clearest one.`

Use [Big Picture](plugins/ash-stack/skills/big-picture/SKILL.md) to check the whole result. Try `$ash-stack:big-picture We keep improving the controls. Can a new user still tell where to start?`

Use [Council Audit](plugins/ash-stack/skills/council-audit/SKILL.md) to check the review itself. Try `$ash-stack:council-audit Are we asking these sketches to prove too much?`

Skills follow the [style note](plugins/ash-stack/STYLE.md): simplified technical English and about 250 words or fewer. Parked ideas are in [BACKLOG.md](BACKLOG.md).

Install from GitHub in Codex:

```sh
codex plugin marketplace add glubsmash/ash-stack
codex plugin add ash-stack@ash-stack
codex plugin add ash-stack-games@ash-stack
```

For local development, use an absolute path to this directory as the marketplace source instead. Refresh the marketplace after source changes, and start a new chat to check discovery. Avoid keeping the same standalone skills enabled alongside the plugins: duplicate copies can lead to ambiguous selection.

[Correction workflow](plugins/ash-stack/tools/README.md) describes local capture, reviewed project records, and opt-in checks.
