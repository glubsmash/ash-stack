# Spec Template

Use these sections in this order. Write `n/a` in a section that does not apply; do not delete it. Use the project's glossary words. Do not use file paths or code, because they go out of date. A prototype snippet that states a decision exactly is the exception: trim it and say where it came from.

## Default roles

Player or user, maintainer, contributor, designer, reviewer, content author, animator, level designer. A `roles` list in `.gatekeeper/policy.json` replaces these.

## Issue body

```markdown
## Stages
- [ ] Destination
- [ ] Roles
- [ ] Stories
- [ ] Decisions
- [ ] Acceptance
- [ ] Visuals
- [ ] Review

## Problem
The problem, for each role it affects.

## Outcome
What is true when this is done, for each role it affects.

## Roles
- **Player:** how the change touches this role.
- **Animator:** none: no animation changes.

## User Stories
### Player
- **P1.** As a player, I want <capability>, so that <benefit>.
### Maintainer
- **M1.** As a maintainer, I want <capability>, so that <benefit>.

## Implementation Decisions
Modules, interfaces, contracts, data shapes, and the decisions behind them.

## Testing Decisions
What a good test checks (behavior, not internals), the test seam, and prior tests to follow. Prefer an existing seam, and the highest one.

## Dependency rationale
Why this work depends on, or blocks, other work.

## Evidence scope
What evidence will show the outcome, and what it will not cover.

## Acceptance
1. <A check a person can verify.> (P1, M1)
- P4: no check: <reason>

## Journey checks
The complete journeys to verify, each with the stories it covers.

## Out of Scope
Work ruled out of this spec, with a reason.

## Visuals
Every visual in spec order, grouped by type, with a link to its section.

## Further Notes

## Decision sub-issues
- [<title>](link): <one-line answer, once resolved>

<details><summary>Original request</summary>

The original issue text, unchanged.

</details>
```
