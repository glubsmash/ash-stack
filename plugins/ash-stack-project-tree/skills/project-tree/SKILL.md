---
name: project-tree
description: Find an opted-in Project Tree map when orienting, following a branch handoff, or recording meaningful project outcomes. Use it to review stale or duplicate branches.
---

# Project Tree

1. Look for `.ash-stack/project-tree.json` at the project root or at the path in the handoff. Read the current branch by stable ID. Without a map, continue the task.
2. Use `python3 ../../tools/project_tree.py --project PROJECT inspect` with the script path resolved from this skill. Add the branch ID to read its path, notes, links, and children. Use this context when it helps the task. Treat status as recorded and check current evidence when it matters.
3. For visual work, open the map in the in-app browser when available. Use the running viewer URL or start the viewer for this project.
4. Use the relevant branch in Orient. With Baton Pass, carry the project-relative map path, branch ID, and essential context in the baton. Follow their existing steps and guardrails.
5. When work yields a meaningful outcome, suggest the parent or node, the proposed fields, and the source if available. Distinguish decisions, proposals, and open questions. For review, cite evidence for stale or duplicate branches and suggest changes for approval.
6. After approval or a direct update request, inspect the branch again. Apply the approved fields with `add PARENT_ID --revision REVISION JSON` or `edit NODE_ID --revision REVISION JSON`. Keep parent links and positions. If the map changes, inspect again and check whether approval still fits. Verify the result from the saved map.

See [setup and field examples](../../README.md).
