# Merge Readiness
**When:** The user asks if a PR is ready to merge, or whether to merge or do a follow-up.
**Steps:**
1. `evidence-mapper`: the claims that make it ready (tests pass, failures match the base branch, the issue is complete), each marked supported or unproven.
2. `impact-mapper`: the effect of merging on the release branch and on other open PRs.
3. `interrogate`: an attempt to break the claim "this is ready". Report only.
4. `ashlop`: a plain verdict (merge, follow-up first, or wait), with real problems kept apart from merge conflicts.
**Stop:** The verdict, the unproven claims, and an explicit "anything else needed?"
**Guardrails:** Restate the user's hard constraints (for example "leave PR X unmerged") before step 1.
