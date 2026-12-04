---
name: oops-log
description: Capture consequential agent mistakes, recurring errors, and user corrections as work happens. Include wrong assumptions, execution failures, and unsupported completion claims; exclude changed requirements and ordinary experiments.
---

# Oops Log

Reconcile known events and pending candidates before handoff or close. Automatic discovery is not guaranteed; classify tool failures before recording them.

1. Identify the work item and the original requirement. Use Gap Finder if the agent misread intent.
2. Capture the assumption, requirement, observable failure, resolution or open status, source, and evidence. Record recurring errors even when the cause is unknown. Write `unknown` for required facts that are not established; never invent them. Link related event IDs in the evidence. Use a new event for each later occurrence or resolution; do not rewrite history.
3. Use the local capture tool described in [Correction workflow](../../tools/README.md). If the tool is not installed, say so. Record the event in your report instead, with the same fields. Omit secrets, raw transcripts, and unnecessary personal data. Capture is local to the Git repository and shared by its worktrees.
4. Before publication, prepare a separate minimal record. Review every field for privacy and accuracy. Publish only explicitly reviewed records under `.ash-stack/`.

At close, list pending candidates and local events for the exact work item and inspect reviewed records under `.ash-stack/corrections/`. Follow linked event IDs and report unresolved items.

Return the event ID, work item, and whether the correction is resolved. Do not treat an ordinary experiment or changed requirement as an agent mistake.
