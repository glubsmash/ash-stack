---
name: baton-pass
description: Preserve continuity during sustained work or consequential pauses. Hand off with a compact checkpoint after 60 active minutes or four context compactions, whichever comes first.
---

# Baton Pass

Use when work approaches the context limit or a pause could cause rework or a risky next step. Skip ordinary pauses. Estimate active time and count known compactions from available signals; do not invent precision.

1. Write a compact checkpoint with the goal and scope; accepted decisions and open questions; verified state and evidence; blockers or uncertainty; next safe action; what the receiver must re-check; and relevant file, tool, or runtime details.
2. At 60 active minutes or the fourth compaction, whichever comes first, start a fresh session with the checkpoint as context. If handoff is unavailable, leave the checkpoint and a continuation prompt; do not imply that handoff occurred.
3. A concrete, evidence-backed reason may justify one bounded extension to a named milestone. State the reason, evidence, and tradeoff. Continue only if the user explicitly chooses; otherwise hand off. Reassess at the milestone.
4. The receiver compares the checkpoint with live state, re-checks dynamic facts, reconciles differences, then resumes from the next safe action.
