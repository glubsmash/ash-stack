# Spec Template

Use these sections in this order. Write `n/a` in a section that does not apply; do not delete it. Use the project's glossary words. Do not use file paths or code, because they go out of date. A prototype snippet that states a decision exactly is the exception: trim it and say where it came from.

## Default roles

Each role has a fixed story prefix. A `roles` map in `.gatekeeper/policy.json` replaces these. A new role gets letters that no other role uses.

| Role | Prefix |
|---|---|
| Player or user | P |
| Maintainer | M |
| Contributor | C |
| Designer | D |
| Reviewer | R |
| Content author | CA |
| Animator | A |
| Level designer | L |

## No check

A story with no acceptance check gets one of these lines in Acceptance:

- `P4: no check: review`: a constraint that a reviewer confirms in the diff or the test stage.
- `D3: no check: playtest`: a tuning or feel judgment made in play.
- `M5: no check: <reason>`: any other reason, written out.

## Verification environments

Choose the smallest environment that can prove each check. A spec can use several.

| Kind | Meaning | Example |
|---|---|---|
| No runtime | Checked without running the product | unit tests, static checks, inspection |
| Isolated harness | Only the parts the check needs, built from empty | a component test with stubs |
| Dedicated fixture | A kept setup for one area | a seeded test database |
| Full environment | The whole integrated product | staging |
| Release build | The shipped product on its target | a production build on a device |

Read the project's environments from this block in AGENTS.md. When it is missing, propose one from the repo. Add it only when the person approves.

```markdown
## Verification environments
| Name | Kind | How to run | Cannot prove |
|---|---|---|---|
```

When a chosen environment does not exist yet, building it is the first slice. Give it stories for a contributor and a reviewer.

## Migrate an existing spec

When the issue is already a spec, such as a `to-spec` spec:

1. Keep each section that matches this template in place. Rename a heading only to match this template, such as Problem Statement to Problem.
2. Keep every story. Group the stories by role and renumber them with prefixes. Add a line that maps old numbers to new IDs, such as `P1–P25 were 1–25`.
3. Add each missing section. Fill Roles first, then the new stories. In a kept Problem or Outcome, add a line for each new role that the section affects. Give each other new role `none: <reason>`.
4. Move a test-stage or environment choice from Testing Decisions into Verification environment. Move a verification record into Results. Keep other sections this template lacks after Further Notes.
5. List lines in other sections that report work done, such as status lines or commit links. Ask the person about them in the session. Move them into Results only when the person agrees. With no answer, leave them in place.
6. Do not use Original request for a migrated spec.
7. Tick a stage only when the person confirms that its section is complete.

## Issue body

```markdown
## Stages
- [ ] Destination
- [ ] Visuals
- [ ] Roles
- [ ] Stories
- [ ] Decisions
- [ ] Acceptance
- [ ] Review

## Problem
The problem, for each role it affects.

## Outcome
What is true when this is done, for each role it affects.

## Solution
How the change works, as the people affected see it. Write `n/a` when the stories say enough.

## Roles
- **Player:** how the change touches this role.
- **Animator:** none: no animation changes.

## User Stories
### Player
- **P1.** As a player, I want <capability>, so that <benefit>.
### Maintainer
- **M1.** As a maintainer, I want <capability>, so that <benefit>.

## Implementation Decisions
Modules, interfaces, contracts, data shapes, and the decisions behind them. Add the touch plan table when the change touches existing systems or authored assets.

## Testing Decisions
What a good test checks (behavior, not internals), the test seam, and prior tests to follow. Prefer an existing seam, and the highest one.

## Verification environment
| Name | Kind | Contents | Cannot prove | Built by | Kept |
|---|---|---|---|---|---|
| <environment> | Isolated harness | <only what the checks need> | <what needs a wider check> | <role, or exists> | yes or no |

## Dependency rationale
Why this work depends on, or blocks, other work.

## Evidence scope
What evidence will show the outcome, and what it will not cover.

## Acceptance
1. <A check a person can verify.> (P1, M1) · <environment>
- P4: no check: review

## Journey checks
Each complete journey to run, with its environment and the acceptance check numbers it covers. Keep run details in Testing Decisions.

## Out of Scope
Work ruled out of this spec, with a reason.

## Visuals
The Previs board link, the key images and the decisions they support. Or `skip: <reason>`.

## Further Notes

## Decision sub-issues
- [<title>](link): <one-line answer, once resolved>

## Results
Written after implementation: verification records and links. Spec Builder does not fill this section, and it does not affect readiness.

<details><summary>Original request</summary>

The original issue text, unchanged.

</details>
```
