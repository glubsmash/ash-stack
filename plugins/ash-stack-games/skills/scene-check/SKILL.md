---
name: scene-check
description: Before you turn a gameplay request or example into a rule or code, play the scene out and change one fact to find what the rule must depend on. Use when a game change says what a player or actor must do, match or confirm; skip for changes with no gameplay rule, such as art or performance.
---

# Scene Check

Use this before you build a gameplay rule from a request or an example. It finds the rule the designer meant, not the most literal one. [Derive Rules](../derive-rules/SKILL.md) turns a whole system into rules.

1. **Play the scene.** For each actor, say what they can see, what they try to do, and what happens next.
2. **Name what the rule depends on.** Say if it is the exact object, its kind, a count, a place or a state. Pick what the player's goal needs, not what is easiest to check in code.
3. **Change one nearby fact.** Swap, move, destroy or add one thing. Check whether the rule changes the outcome. If a change leaves the player no way forward, treat the rule as wrong.
4. **Find the reason.** If the outcome changes, look for a reason in the game. Check it against the rules already accepted and the intent log (in the `ash-stack` plugin).
5. **Ask if it is still unclear.** Describe the scene and the changed fact. Ask the user what should happen. Do not build that rule until they answer.

Example: a customer confirms an order. The rule depends on the product kind, not the exact items. If an item is destroyed, a rule on the exact items leaves no way to finish.

Return the scene, what the rule depends on, each changed fact with its outcome, and any question for the user. Write in the [style note](../../STYLE.md) style.
