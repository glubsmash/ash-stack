# Scoped Change
**When:** The user wants a change with tight scope and existing behavior kept, such as "proceed, keep scope tight, preserve existing behavior".
**Steps:**
1. `gap-finder`: the outcome, the scope limit, and the behavior that must not change, marked explicit or inferred.
2. `intent-log`: each "do not touch" item recorded as a guardrail line.
3. `touch-plan`: how the change will touch each existing system, approved before any edit.
4. `impact-mapper`: what the change affects, from the touch points.
5. `evidence-mapper`: checks for the preserved behavior, run once before the change as a baseline, and the same checks after it.
**Stop:** Any mismatch is reported before a fix is chosen, and the user approves the fix.
**Guardrails:** No edits outside the scope. In a game project, add `apply-rules` from `ash-stack-games` if rules exist.
