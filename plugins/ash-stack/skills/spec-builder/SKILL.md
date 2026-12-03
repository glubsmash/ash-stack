---
name: spec-builder
description: Build a spec on a GitHub issue in stages, with user stories for every role, acceptance checks and optional visuals. Use when work needs a spec, or Gatekeeper finds no ready spec. Stops at the published spec; skip ticket breakdown.
metadata:
  credits: "Adapted from Matt Pocock's to-spec and wayfinder skills (MIT), https://github.com/mattpocock/skills"
---

# Spec Builder

The spec is the issue. Keep all state there, not in the chat. Use the [template](template.md).

1. **Find the issue.** Use the issue the work starts from. Move a plain request, unchanged, into "Original request". [Migrate](template.md#migrate-an-existing-spec) an existing spec. With no issue, create one after Destination, when the person approves.
2. **Destination.** Use [In My Words](../in-my-words/SKILL.md) for the problem, outcome and solution. The person settles it. Then run [Previs](../previs/SKILL.md), or link its board if one exists. It can end in `skip`.
3. **Roles.** Propose each role from the policy's `roles` or the [defaults](template.md#default-roles), with how the change touches it. The person settles it. A role with no stories gets `none: <reason>`.
4. **Stories.** Write stories for each role with its prefix, such as `P3`. Scale the count to the complexity and to how easily an assumption changes direction.
5. **Decisions.** Draft implementation, testing and dependency decisions with [Touch Plan](../touch-plan/SKILL.md) and [Impact Mapper](../impact-mapper/SKILL.md). Choose the [verification environment](template.md#verification-environments) for each check. For gameplay, use the Domain Design recipe.
6. **Acceptance.** Each check cites story IDs and its environment. Each story has a check or a [`no check`](template.md#no-check) line.
7. **Review.** The person reads the whole spec and approves the publish.

Draft from context, then interview the person to fill each gap. Treat each question in the Previs board's Raised list as a gap. When Previs skips, offer one visual at a stage only when a question needs it.

**Before a session ends,** write each finished section and tick its stage. For a question that one session cannot settle, propose a decision sub-issue: research, prototype, grilling or task. Resolve one sub-issue per session. Record its answer on the spec, then close it.

The spec is **ready** when every stage is ticked and no sub-issue is open. Never write Results. Return the issue link, stage status and open sub-issues.
