---
name: journey-verifier
description: Design or repair journey checks when timing, choices, competing activity or changing conditions affect whether the scenario occurs and what success means.
---

# Journey Verifier

Verify the accepted observable outcome. A sequence that happened once is not a repeatable setup; inspect how the journey actually occurs before designing the check.

1. **Define the claim.** Identify the starting condition, real trigger and observable result. Separate preparation from the behavior being tested. Split independent claims unless their continuity matters. Internal signals explain an outcome; they do not replace it.
2. **Account for variation.** Identify conditions that can change the journey, such as timing, choices, competing activity and availability. Verify them when needed, not just during setup. Resolve uncertain prerequisites before an expensive run.
3. **Arrange conditions, not success.** Control prerequisites while preserving the behavior under examination. Explain consequential interventions and what they prevent the test from proving. Do not inject results, bypass relevant decisions or suppress interruptions whose handling matters. A smaller reproduction must retain the relevant failure mechanism.
4. **Observe meaningful results.** Confirm the trigger occurred, then check required outcomes while allowing legitimate differences in sequence or timing. Use bounded waits tied to progress and capture brief events that polling could miss. A behavior that never ran is untested. Preserve decisive evidence before failure or cleanup can erase it.
5. **Choose an economical method.** Use focused automation, existing live evidence or ordinary use with passive observation. Reuse suitable tools. Check that a staged scenario is usable before handing it to someone, and preserve their control over stopping it.

Match conclusions to the method:

- An arranged scenario establishes behavior under those conditions.
- Focused variations establish coverage of those differences.
- Claims about ordinary frequency or reliability require representative observations and a justified sampling plan. Retain unsuccessful trials; retrying until success proves neither.

A seed helps reproduce choices but may not control timing or external systems. For example, delaying a response can test waiting behavior, but cannot establish normal service latency.

When a check fails, use evidence to locate the first divergence and distinguish a system failure from a problem with the check; leave uncertain causes unresolved. Missing prerequisites can themselves reveal real defects. Preserve failed results and report partial evidence separately.

Repeat costly runs only for a changed premise, a new discriminating observation or planned sampling. After two attempts fail before reaching the intended behavior, reassess the method even if different prerequisites failed. Follow the user's stop conditions.

Keep a compact brief in working context or beside the test: **claim → conditions and variation → controls and limits → trigger and observations → evidence and stopping rule**. No separate document is required.
