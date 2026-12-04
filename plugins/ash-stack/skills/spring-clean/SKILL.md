---
name: spring-clean
description: Find stale documentation, fixtures and leftover agent files in a repo or a path, and report what to delete, update or keep. Use when a project has collected old plans, notes, test data or docs; skip when the user wants code refactored.
---

# Spring Clean

Use this to find clutter. It reports first and changes nothing. The scope is the full repo by default. The user can name a path.

1. **Set the scope.** Confirm the repo or path. Skip generated folders, dependencies and version history.
2. **Collect candidates.** Look for:
   - docs that describe code that changed
   - plans, handoff notes, scratch logs and reports left by agents
   - fixtures, sample data and test files nothing uses
   - instruction files (such as `AGENTS.md`) that no longer match the project
   - review clips left in `.ash/clips/` or the project's evidence folder
3. **Prove each candidate.** Keep a finding only with evidence: no references found, a contradiction with the current code, or a last-change date well before the code it describes. Name the proof. If you cannot prove it, mark it "unsure", not stale.
4. **Argue for keeping it.** For each "delete" or "update" finding, use [Interrogate](../interrogate/SKILL.md) on the claim "this is stale". Look for a reason to keep: a reference, a test, a script that reads it, a link from another doc, a recent change. A reason found moves it to Keep, with that reason. Every Keep entry states its reason.
   - **Delete:** nothing uses it, and no reason to keep survived.
   - **Update:** useful but wrong. Say what to change.
   - **Keep:** a reason to keep survived.
5. **Wait.** Delete or edit nothing until the user approves each group. Prefer version history over a backup file, and tell the user how to recover anything removed.

Return the three groups with the evidence for each item, plus the "unsure" items and what was skipped. Write in the [style note](../../STYLE.md) style.
