---
name: gap-finder
description: Find where an agent's reading or result first departed from what the user intended, then repair the shared reading. Use when the user signals a mismatch ("that's not what I meant", "technically right but…", "why did you change X?"), when a plan meets the wording but may miss the intended effect, or when an ambiguity could change scope, priority, preserved behavior, or success. Skip routine preference tweaks. To check whether outcome claims are supported, use Evidence Mapper. To state your reading before you act, use In My Words.
---

# Gap Finder

1. **Anchor intent.** Record: desired outcome/effect · constraints and agreed decisions · behavior to preserve · success condition. Mark each as *explicit* or *inferred*. Fill gaps from available context before asking.
2. **Classify.** Compare the anchor with the agent's reading and result.
   - Reading matched intent, execution failed → note it in one line, exit, and debug normally.
   - No gap → say so and continue.
   - Reading departed → continue.
3. **Locate the first consequential gap.** This is the earliest phrase, assumption, or decision that, if corrected, would have prevented the later problems, and that changes scope, priority, preserved behavior, or success. List any later gaps as unconfirmed; don't fix them yet.
4. **Verify minimally.** Use the cheapest check that tells the plausible explanations apart (re-read the source message, compare against a prior decision, inspect the artifact). Mark what stays unknown.
5. **Repair.**
   - If context resolves it, state the corrected reading and apply it.
   - If materially different readings remain, ask one question with a recommended default and its tradeoff.
   - If the user's intent conflicts with itself, surface the tradeoff; don't choose silently.
6. **Re-check against the anchor**, not just the correction, before extending the work. Keep fixes within scope.

## Output: gap note (≤6 lines, shown to user)
- **Intent:** …
- **Agent read it as:** …
- **Consequence:** …
- **First gap + evidence:** …
- **Correction / next check:** …
- **Status:** resolved / needs answer / unknown: …

## Example
User: "Simplify the onboarding flow." The agent removed the tutorial step. The user said the tutorial should stay.
- **Gap:** the agent read "simplify" as "fewer steps"; the user meant less text per step.
- **Evidence:** an earlier message said "the tutorial is the best part."
- **Correction:** restore the tutorial and cut the copy instead.