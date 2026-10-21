---
name: gap-finder
description: Find where an agent's reading or result first departs from the user's intended effect. Use when ambiguity could shape a consequential decision, literal compliance may miss the point, or the user signals a mismatch.
---

# Gap Finder

Use at a consequential translation point—where the user's words become a plan, choice, action, or claim. Apply when:

- Ambiguity or an unstated assumption could change scope, priority, agreed decisions, behavior to preserve, or success.
- A plan or result satisfies the wording literally but may miss the effect or experience the user intended.
- The user corrects, rejects, or reframes the agent's interpretation.

Absorb routine preference updates directly; use Gap Finder when an update reveals a misunderstanding that could change the outcome.

1. Set the **intent anchor**: the outcome and effect the user wants, constraints and agreed decisions, behavior to preserve, and success condition. Separate what is explicit from what is inferred; use available context before asking.
2. Compare that anchor with the agent's reading, plan, choices, and result. Point to the first consequential shift: the phrase, assumption, decision, or action where the intended effect changed. State why it matters, and distinguish a misreading from execution that departed from a sound reading.
3. Trace only far enough to explain the gap. Use relevant messages, decisions, artifacts, or observed results. Choose the smallest useful check to distinguish plausible explanations; mark what remains unknown when evidence cannot settle it.
4. **Repair the shared reading.** If context resolves the gap, state the corrected interpretation plainly and carry it into the work. If materially different readings remain, ask one focused question; include a recommendation and tradeoff when useful.
5. Check the result against the intent anchor before extending the work. Keep any requested correction within scope and check the same intended outcome or path. If the reading was sound and only execution failed, close the gap pass and continue with ordinary diagnosis.

Return a concise gap note: **intent anchor → agent reading → consequence → first gap and evidence → next check or correction → status and uncertainty.** Use Evidence Mapper when the task is specifically to assess whether outcome claims are supported.
