---
name: test-scenario
description: Design test scenarios for a game feature or mechanic while it is being built. Use when a new feature or rule needs tests, and when you must define how it fails; skip for the final cull (use Test Lock).
---

# Test Scenario

Use this to plan scenarios for one feature during development. Many scenarios are fine here. [Test Lock](../test-lock/SKILL.md) later keeps only a few. [Journey Verifier](../../../ash-stack/skills/journey-verifier/SKILL.md) handles timing and changing conditions. [Test Environment](../test-environment/SKILL.md) builds the setup.

**Together mode.** If the user asks to design the scenarios together, interview them first. Use the grilling skill if it is installed. Otherwise ask one round of numbered questions, each with your recommended answer, and wait for their reply. Then continue with the steps.

1. **State the requirement.** Write what the feature must do in one sentence, from the design and not from the code.
2. **Define the failure conditions.** List each way the feature can fail. For each, write what the player or the game would show.
3. **Write the scenarios.** Give each one a setup, an action, and an expected result. Take the expected result from the requirement. Never take it from running the code.
4. **Pair every "must not happen" with a "must happen".** The pair shows the check can see a break.
5. **Run it first and confirm it fails.** Run each new scenario before the feature works. It must fail for the reason you expect. If it passes, the scenario is wrong.
6. **Drop a bad scenario.** A scenario that mocks the thing it tests, depends on timing, or breaks when internals change gives false confidence.

Return the requirement, the failure conditions, and the scenarios. Mark each with its failure condition and whether it failed first. Write in the [style note](../../STYLE.md) style.
