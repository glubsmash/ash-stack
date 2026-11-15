---
name: correction-ledger
description: Capture a consequential agent mistake or user correction while work is in progress. Use when an assumption, execution, or completion claim was wrong; exclude changed requirements and ordinary experiments.
---

# Correction Ledger

Record each consequential correction when recognized. Reconcile known corrections before handoff or close. Automatic discovery is not guaranteed; classify tool failures before recording them.

1. Identify the work item and the original requirement. Use Gap Finder if the agent misread intent.
2. Capture the mistaken assumption, observable failure, corrected requirement, resolution or open status, source, and evidence. Use a new event to update an earlier one; link its ID in the evidence. Do not rewrite history.
3. Use the local capture tool described in [Correction workflow](../../tools/README.md). Omit secrets, raw transcripts, and unnecessary personal data. Capture is local to the Git repository and shared by its worktrees.
4. Before publication, prepare a separate minimal record. Review every field for privacy and accuracy. Publish only explicitly reviewed records under `.ash-stack/`.

At close, list local events for the exact work item and inspect reviewed records under `.ash-stack/corrections/`. Follow linked event IDs and report unresolved items.

Return the event ID, work item, and whether the correction is resolved. Do not treat a failed experiment or changed requirement as an agent mistake.
