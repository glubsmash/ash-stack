# Design Refinement
**When:** The user is shaping a structure, such as tiers, stages or categories, and trims, renames or reorders the agent's proposal.
**Steps:**
1. `in-my-words`: the design question and its scope, restated, with each part marked explicit or inferred.
2. `impact-mapper`: the effects of the proposal on connected rules, including edge cases and delayed after-effects.
3. `beat-planner`: the order and pacing, only if the design is a sequence. Skip it otherwise.
4. `intent-log`: each approved part and each rename recorded.
**Stop:** The user approves named parts. Parts they have not approved stay open.
**Guardrails:** Propose the smallest structure first. Add no extra layer before the concept needs it. Check each new word against the existing terms, and keep one name per concept.
