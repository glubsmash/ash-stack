# Pre-Merge Review
**When:** The user wants an independent review before a merge, such as "have a subagent review it first, and merge only if it passes and the issue is complete".
**Steps:**
1. `evidence-mapper`: the claims the PR makes and the issue's acceptance conditions, each marked supported or unproven.
2. `interrogate`: a review by a separate reviewer of the code, flow and sequencing. Report only; no fixes.
3. `workflow-reset`: whether another review round is worth its cost. Skip it on a clean pass.
**Stop:** A pass or fail, and a check that the issue is complete. On a pass with a complete issue, merge only if the user has allowed it. If the issue is not complete, continue the work and do not merge.
**Guardrails:** The reviewer does not fix. Restate the user's hard constraints first.
