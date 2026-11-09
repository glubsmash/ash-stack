---
name: apply-rules
description: Check game code against rules already written with Derive Rules, and keep the rules in sync as the code changes. Use when rules exist and the implementation changed or must be verified; skip when no rules exist yet.
---

# Apply Rules

Use this to check code against existing rules. Make the rules first with [Derive Rules](../derive-rules/SKILL.md). Change only the rules and their model. Never change the game code.

1. **Run the check as it stands.** Do this before any change. A pass shows only that the old description still holds.
2. **Diff the covered code since the last sync commit.** Put each change in one class:
   - no effect on the rules
   - the model no longer describes the code
   - the promise changed on purpose (cite the evidence)
   - the promise may be broken
3. **Update the model from the code.** Do not shape it to make the check pass. Never weaken a rule to make it pass.
4. **Judge each result.**
   - A pass must still fail on a deliberately broken variant. If it does not, the check proves nothing.
   - A fail gets its breaking sequence replayed against the real code. If it happens, it is a bug. If it does not, the model drifted: fix the model.
5. **Record the sync commit.** Move it only after you confirm the model matches the code.

Return one outcome per rule: in sync, updated, bug, or blocked. Add the evidence for each. Write in the [style note](../../STYLE.md) style.
