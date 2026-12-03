---
name: ash-stack-games
description: Choose an ash-stack-games skill when the user works on a game system, mechanic, scene or its tests, or asks to route game work through ash-stack-games.
---

# Ash Stack Games

Match the situation to one skill, read it, and follow it within the user's scope. If several fit, start with the one that settles the biggest unknown. Do simple work directly.

| Situation | Skill |
|---|---|
| A gameplay request is about to become a rule or code | [Scene Check](../scene-check/SKILL.md) |
| A gameplay system needs rules written down | [Derive Rules](../derive-rules/SKILL.md) |
| Agreed rules need state owners and allowed operations | [Domain Contract](../domain-contract/SKILL.md) |
| Rules exist and the code changed or needs checking | [Apply Rules](../apply-rules/SKILL.md) |
| A new feature needs tests, and how it fails | [Test Scenario](../test-scenario/SKILL.md) |
| A finished feature has too many tests | [Test Lock](../test-lock/SKILL.md) |
| A scenario needs a scene or setup | [Test Environment](../test-environment/SKILL.md) |
| An agent will change an Animator, graph, Timeline, prefab, scene or ScriptableObject | [Asset Touch](../asset-touch/SKILL.md) |

**Feature and spec design.** To define a gameplay feature, develop its spec, or prepare an implementation issue, check Domain Design in Recipe Book (in `ash-stack`). To picture a feature first, use Previs (in `ash-stack`). Use it when the task needs a connected model; handle a simple, already-defined change directly.

**Close calls**
- Derive Rules writes the rules. Apply Rules checks code against them.
- Scene Check finds what one rule must depend on. Derive Rules writes down a whole system.
- Test Scenario makes many candidates during development. Test Lock keeps a few at the end.
- Test Scenario says what the setup must hold. Test Environment builds it.
- To show a flow to the user as a clip, use Clip Proof (in the `ash-stack` plugin).

**Not a game task?** Use the `ash-stack` plugin and its router. It covers intent, impact, evidence, attacking a claim, timing, clear writing and images.
