---
name: derive-rules
description: Turn a gameplay system into formal rules that can be checked. Use when a game system needs rules written down before it is built or verified; skip for one-off behavior with no state.
---

# Derive Rules

Use this to turn how a system should play into rules you can check. Use [Apply Rules](../apply-rules/SKILL.md) to check the code against them. A formal tool (such as TLA+) is optional.

1. **Map the hidden state machines.** Find states hidden in flags, phases and modes that must stay in sync. Name each state and step in the designer's words, not variable names. Keep independent parts as separate machines.
2. **Write each rule as an invariant.** Run [Scene Check](../scene-check/SKILL.md) on each rule taken from an example. An invariant is a statement that must always be true, in words the designer agrees with. If the model lacks a variable for it, add one. Never weaken a rule to make it hold.
3. **List the actions.** Write every way the system can change as a named action. Add a "Done" action if the system correctly ends in a state with no moves.
4. **Keep the map small.** Aim for 20 arrows or fewer. Shorten labels first. Hide a step only if every state stays reachable, and say what you hid.
5. **Break it.** Search for an action sequence that violates a rule. Replay it if the game can run the behavior you modeled. If the replay does not reproduce the break, fix the model. For planned behavior, mark replay pending.

Return the state machines, the invariants in plain words, the action list, and each breaking sequence with its replay result or pending status. Write in the [style note](../../STYLE.md) style.
