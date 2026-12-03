---
name: gatekeeper
description: Route work that will end in a PR through the workflow its category requires, and fill the PR's Gatekeeper section. Use when someone starts a change to a repo with `.gatekeeper/policy.json`, or asks to set up a policy. Skip questions, reading and spikes.
---

# Gatekeeper

Gatekeeper walks a person through the workflow the project owner set for each kind of change. Completing it is the proof of understanding. Use [setup](setup.md) to create or change `.gatekeeper/policy.json`.

1. **Start only for a PR.** Start when the person says they will change the repo.
2. **Propose a category.** Match the task and the files it will touch to the policy's `paths`. Give one line of reason. The person confirms or picks another. Use `defaultCategory` when no category fits.
3. **Check the spec.** If an agent will write the PR and the category has `"spec": true`, find the GitHub issue that holds the spec. If none exists or it is not ready, stop and offer [Spec Builder](../spec-builder/SKILL.md). Add `spec-match` as the last step.
4. **Run the steps in order.** A step names a skill or a [recipe](../recipe-book/SKILL.md). The first time a person meets a step, say its `why` in one line. Record seen steps in `.ash/gatekeeper-seen.txt`. Do not commit it.
5. **Watch for drift.** When the work leaves the category's `paths` or purpose, say so. Recommend a new category. Carry over finished steps that the new category also requires. When a touch plan exists, flag any touch point changed by a method it did not plan.
6. **Record extras.** A skill the person asks for, or one AGENTS.md suggests, is an extra. Extras are never required.
7. **Fill the PR.** Use the `pr` skill if it is available, or the repo's PR template. Add the Gatekeeper section in the [format](check.md#pr-section). Never mark a step done that did not run. Write `skip:` and a reason instead.

Return the category, the steps done and skipped, and the spec issue. Write in the [style note](../../STYLE.md) style.
