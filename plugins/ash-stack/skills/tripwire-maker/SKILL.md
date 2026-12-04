---
name: tripwire-maker
description: Review corrections and recurring errors at issue, PR, sprint, or project close. Use when the user wants to turn observed failures into lasting checks.
---

# Tripwire Maker

1. Collect local and reviewed corrections for the exact work item. Include linked events and unresolved items. Compare them with the original requirements and evidence.
2. Group the relevant failures. For each, state the known cause or mark it unknown, proposed invariant, scope, evidence, and the smallest executable check. Mark cases with no reliable deterministic check for human review.
3. Present all material candidates together. Interview the user to select checks and tradeoffs. One serious correction can justify a check. Do not infer approval from this skill.
4. Implement only approved checks. Prove each rejects a reproduction of the mistake and accepts valid examples. Run the check against the intended project scope. Use Evidence Mapper to report the proof and its limits.
5. Keep project-specific rules in the project. Propose a reusable mechanism for ash-stack only when it generalizes, has safe configuration and both failing and passing examples, and the user approves promotion. Projects opt in to a pinned mechanism version.

Use [Correction workflow](../../tools/README.md) for the provided mechanism. If it is not installed, say so and work from the corrections in reports. For game ownership, use Domain Contract when useful. Apply Rules remains a review of rules, not an implementation tool. Use Test Lock when reducing completed game scenarios.

Return candidates, decisions, checks and evidence, unresolved corrections, and any deferred promotion.
