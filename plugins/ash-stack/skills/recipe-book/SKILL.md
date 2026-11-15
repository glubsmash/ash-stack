---
name: recipe-book
description: Check whether a saved recipe fits the task, and run it. Use at the start of a task that looks like a known workflow: status check, merge readiness, plain-language explanation, handoff, issue for the next worker, pre-merge review, scoped change, shaping a structure, decisions for the user, modeling a gameplay domain, verifying a game mechanic, or hardening work from corrections; skip when one skill handles the task.
---

# Recipe Book

A recipe is an ordered set of ash-stack skills for one workflow. Match the task to an entry below, open its file, and run it. Use [Create Recipe](../create-recipe/SKILL.md) to add one.

1. **Match.** Pick the entry whose situation fits. Name it in one line. If none fits, use the [router](../ash-stack/SKILL.md) and do not mention recipes.
2. **Show the plan.** Copy the recipe's steps into the todo list word for word. A step you skip stays in the list as `skip: <reason>`. Do not drop a step without saying so.
3. **Run the steps in order.** For each step, read that skill and follow it within the user's scope. Use only what the step says it returns. Keep a one-line result for each step.
4. **Respect the stop line.** Stop at the recipe's "Stop" condition, or when the user stops you. Add no steps.
5. **Carry guardrails.** Before any step that changes something, restate every active "do not touch" line from the [intent log](../intent-log/SKILL.md).

Return the recipe's result, then the steps run, the steps skipped (with reason), and the open questions. Write in the [style note](../../STYLE.md) style.

## Recipes

- **Close and Harden.** Review corrections and turn approved candidates into checks. `recipes/close-and-harden.md`
- **Orient.** "where are we", "what's the status", "what next". `recipes/orient.md`
- **Merge Readiness.** Is a PR ready to merge; merge or follow up. `recipes/merge-readiness.md`
- **Pre-Merge Review.** An independent review before a merge, and merge only if it passes. `recipes/pre-merge-review.md`
- **Scoped Change.** "Proceed, keep scope tight, preserve existing behavior." `recipes/scoped-change.md`
- **Decision Batch.** Several decisions for the user, or "I can't answer a list of questions". `recipes/decision-batch.md`
- **Explain.** A plain-language explanation of a PR, issue or result; "I don't understand". `recipes/explain.md`
- **Handoff.** Move work to a new lead or chat. `recipes/handoff.md`
- **Issue for Next Worker.** An issue or comment with full context and tags. `recipes/issue-for-next-worker.md`
- **Design Refinement.** The user trims, renames or reorders a proposed structure. `recipes/design-refinement.md`
- **Domain Design.** A game design document or feature proposal needs an approved gameplay model. Needs `ash-stack-games`. `recipes/domain-design.md`
- **Games Verify.** A game mechanic was added or changed and needs verifying. Needs `ash-stack-games`. `recipes/games-verify.md`
