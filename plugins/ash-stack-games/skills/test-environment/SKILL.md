---
name: test-environment
description: Build the specific test setup a game scenario needs, such as a scene with placed objects, actors and conditions. Use when a scenario needs a repeatable starting state; skip when an existing setup already fits.
---

# Test Environment

Use this to build the setup a scenario runs in. [Test Scenario](../test-scenario/SKILL.md) says what the setup must contain. When a spec names a verification environment, build that one. Do not assume the main game scene exists or stays stable.

| Kind (Spec Builder) | In a game |
|---|---|
| No runtime | edit-mode tests, graph or data inspection |
| Isolated harness | a blank map or stage with only the actors the check needs |
| Dedicated fixture | a kept feature stage for one area |
| Full environment | the main game scene |
| Release build | a player build on its target platform |

1. **List what the scenario needs.** Write the actors, objects, layout, starting values and conditions. Include only what the scenario needs.
2. **Build it from an empty state.** The setup must reach a usable state from nothing, with no leftover data. "Ready" means a scenario can run, not that a process answers.
3. **Use stable handles.** Find objects by name or ID, not by screen position or load order.
4. **Add a read-only check.** Make a quick check that answers "is this setup worth using?" Run it before each scenario and again after anything unexpected.
5. **Keep runs apart.** Two runs must not change each other's state. Do not drive a shared setup that another run uses.
6. **Tear down safely.** Remove the setup and scratch state. Do not remove the evidence (logs, captures, results). Check that the evidence is still there.
7. **Run it once, end to end.** A setup that never ran is a draft. If you proved it in a stand-in, list what the stand-in did that the real target will not.

Return the setup (how to build it, check it, and tear it down) and the result of the one end-to-end run. Write in the [style note](../../STYLE.md) style.
