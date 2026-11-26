---
name: project-tree
description: Offer Project Tree use for orientation, handoffs, and delivery in projects with a map. Read the relevant branch, record approved outcomes, and review stale or duplicate branches.
---

# Project Tree

1. Find `.ash-stack/project-tree.json` at the project root or at the path named in the handoff. Without a map, continue the task.
2. Ask once whether to use the Project Tree. Honor an explicit choice for the task or a standing project preference. For delivery, offer **Use and record the outcome** (recommended), **Read only**, and **Skip**. Explain that the first option authorizes reading the map and saving a routine outcome entry. For orientation or handoff, offer **Use it** and **Skip**. Continue independent work while waiting. Use the map once the user opts in.
3. Use `python3 ../../tools/project_tree.py --project PROJECT inspect` with the script path resolved from this skill. Identify the relevant entry by stable ID or tell the user that the task has no entry. Add the ID to `inspect` to read its path, notes, links, and children. Base delivery status on current evidence.
4. Use the relevant branch in Orient. With Baton Pass, carry the project-relative map path, branch ID, and essential context in the baton. Follow their existing steps and guardrails.
5. When the user asks to see the map, open the live viewer in the in-app browser. Verify that the expected project loads on the user's browser host. Report a connection limit on that surface. Use another surface only at the user's request.
6. When the user chose **Use and record the outcome** or directly requested an update, update the relevant entry or add a task under a clear parent. Record the observed status and the issue or PR links. Ask when placement is ambiguous or the change would reorganize the map. For a tree review, cite evidence for stale or duplicate branches and propose changes for approval.
7. Inspect the map again before writing. Apply the approved fields with `add PARENT_ID --revision REVISION JSON` or `edit NODE_ID --revision REVISION JSON`. Preserve existing parent links and positions. If the map changes, inspect it again and confirm that the approved change still fits. Verify the saved result and give the user the entry path and the recorded outcome.

See [setup and field examples](../../README.md).
