---
name: test-lock
description: At the end of a project or feature, keep only the one to three most representative scenarios as permanent verification and cull the rest. Use when a feature is done and its many scenarios should shrink to a few; skip during development (use Test Scenario).
---

# Test Lock

Use this to turn many scenarios into a few permanent ones. [Test Scenario](../test-scenario/SKILL.md) makes the candidates. Be ruthless: fewer, stronger scenarios are the goal. If the project has a test policy, it wins. It decides which kinds of tests stay, who must approve a change to the kept set, and how old tests are retired.

1. **Collect the candidates.** List the scenarios Test Scenario made for this feature, and the failure each one covers. Tests that existed before are not candidates unless the user says so.
2. **Group by failure mode.** Scenarios that catch the same failure are duplicates. Keep the strongest one of each group.
3. **Prove each one catches a break.** Break the feature on purpose. The scenario must fail. If it still passes, cull it.
4. **Interrogate the survivors.** Use Interrogate (in the `ash-stack` plugin) on the claim "these scenarios represent the feature". Look for a real break that none of them catches. If one gets through, add or swap a scenario.
5. **Lock one to three per feature.** Pick the ones that together cover the main failure modes. Record each in a feature entry: what it proves, how to run it, and which failure mode it covers.
6. **Cull the rest.** Remove the other scenarios. Note the cull in the entry. Do not keep them "just in case".

Return the locked scenarios with their entries, and the list of culled scenarios with the reason for each. Say which failure modes the locked set does not cover. Write in the [style note](../../STYLE.md) style.
