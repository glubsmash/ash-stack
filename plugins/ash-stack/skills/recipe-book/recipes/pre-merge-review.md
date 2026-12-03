# Pre-Merge Review
**When:** The user wants an independent review before a merge, such as "have a subagent review it first, and merge only if it passes and the issue is complete".
**Steps:**
1. `evidence-mapper`: the claims the PR makes and the issue's acceptance conditions, each marked supported or unproven.
2. Touch match: each touch point in the diff used the method in the touch plan. Flag any unplanned method or side door. Skip it when there is no touch plan.
3. Gatekeeper check: the PR's Gatekeeper section, checked against the [rules](../../gatekeeper/check.md#rules). Skip it when the repo has no `.gatekeeper/policy.json`.
4. `interrogate`: a review by a separate reviewer of the code, flow and sequencing. Report only; no fixes.
5. `workflow-reset`: whether another review round is worth its cost. Skip it on a clean pass.
**Stop:** A pass or fail, and a check that the issue is complete. On a pass with a complete issue, merge only if the user has allowed it. If the issue is not complete, continue the work and do not merge.
**Guardrails:** The reviewer does not fix. Restate the user's hard constraints first.
