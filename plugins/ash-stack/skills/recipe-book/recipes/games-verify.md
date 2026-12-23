# Games Verify
**When:** The user adds or changes a game mechanic and wants it verified.
**Steps:**
1. `derive-rules`: the state machines and the rules the mechanic must always keep.
2. `test-scenario`: scenarios and failure conditions drawn from those rules.
3. `journey-verifier` (from `ash-stack`): the scenarios where timing, choices or competing activity change the outcome.
4. `test-environment`: the setup each scenario runs in, from the spec's verification environment, built and checked.
5. `human-mode` (from `ash-stack`): observe what happens when the result lacks context. Skip it when existing evidence answers the question.
6. `apply-rules`: the code checked against the rules, with any breaking sequence replayed.
7. `test-lock`: one to three scenarios kept. Skip it until the feature is done.
8. `clip-proof` (from `ash-stack`): a short clip of each flow the user must see. Skip it when a still image or a log shows the behavior.
9. Offer [Experience Review](experience-review.md) if success depends on interpreting player-facing cues. Keep usability findings separate from rule checks.
**Stop:** Each rule is in sync, updated, a bug, or blocked, the evidence is listed, and any clips are deleted after review.
**Guardrails:** Change rules and tests only, not game code, unless the user asks for a fix. Never weaken a rule to make it pass.
