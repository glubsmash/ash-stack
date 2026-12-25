---
name: recipe-book
description: "Check whether a saved recipe fits the task, and run it. Use at the start of a task that looks like a known workflow: status check, merge readiness, plain-language explanation, handoff, issue for the next worker, pre-merge review, scoped change, a change to an authored asset, seeing an idea before a spec, trying and iterating on a prototype, shaping a structure, decisions for the user, modeling a gameplay domain, verifying a game mechanic, hardening work from corrections, reviewing usability or regressions, testing proposals, comparing designs, checking independent learning, auditing assumptions, or diagnosing feedback; skip when one skill handles the task."
---

# Recipe Book

A recipe is an ordered set of ash-stack skills for one workflow. Match the task to an entry below, open its file, and run it. Use [Create Recipe](../create-recipe/SKILL.md) to add one.

1. **Match.** Pick the entry whose situation fits. Name it in one line. If none fits, use the [router](../ash-stack/SKILL.md) and do not mention recipes.
2. **Set the path.** Follow the recipe's required steps and guardrails. For conditional steps, choose those that address the task's actual uncertainties and risks. Keep the user informed about meaningful choices; do not create a formal plan for a small task solely because a recipe exists.
3. **Run the steps.** Read and follow each selected skill within the user's scope. Carry forward its relevant result. Revisit an earlier step when new evidence changes the design.
4. **Respect the stop line.** Stop when the requested outcome and the recipe's applicable completion conditions are met, or when the user stops you. Follow the user's instructions and authorization for publishing, implementation, and approval.
5. **Carry guardrails.** Before changing something, check the active "do not touch" instructions and accepted decisions relevant to the change.

Return the requested result, the meaningful open questions, and any material limits. Report skipped work when the user needs it to understand the result. Write in the [style note](../../STYLE.md) style.

For participant work, delegate isolation, profiles, session records and evidence limits to `persona-test`. If the simulation cannot run, mark it unrun and continue independent checks.

## Recipes

- **Close and Harden.** Review corrections and turn approved candidates into checks. `recipes/close-and-harden.md`
- **Orient.** "where are we", "what's the status", "what next". `recipes/orient.md`
- **Merge Readiness.** Is a PR ready to merge; merge or follow up. `recipes/merge-readiness.md`
- **Pre-Merge Review.** An independent review before a merge, and merge only if it passes. `recipes/pre-merge-review.md`
- **Scoped Change.** "Proceed, keep scope tight, preserve existing behavior." `recipes/scoped-change.md`
- **Authored Change.** An agent changes something a person authors in a tool, such as an Animator or a graph. `recipes/authored-change.md`
- **Idea Pitch.** See an idea as a pack of visuals before deciding it needs a spec. `recipes/idea-pitch.md`
- **Prototype Loop.** Try an idea, review it and improve it, from thumbnails to a working prototype, before a spec. `recipes/prototype-loop.md`
- **Decision Batch.** Several decisions for the user, or "I can't answer a list of questions". `recipes/decision-batch.md`
- **Explain.** A plain-language explanation of a PR, issue or result; "I don't understand". `recipes/explain.md`
- **Handoff.** Move work to a new lead or chat. `recipes/handoff.md`
- **Issue for Next Worker.** An issue or comment with full context and tags. `recipes/issue-for-next-worker.md`
- **Design Refinement.** The user trims, renames or reorders a proposed structure. `recipes/design-refinement.md`
- **Domain Design.** Define a gameplay feature, develop its spec, or prepare an implementation issue that needs a connected gameplay model. Needs `ash-stack-games`. `recipes/domain-design.md`
- **Games Verify.** A game mechanic was added or changed and needs verifying. Needs `ash-stack-games`. `recipes/games-verify.md`
- **Experience Review.** Does the experience match our intent? Can newcomers start unaided? Did usability regress? Includes Cold Start and Experience Regression. `recipes/experience-review.md`
- **Proposal Pressure Test.** What could an audience misunderstand or challenge before I present this? `recipes/proposal-pressure-test.md`
- **Design Bake-Off.** Which alternative best serves the user? `recipes/design-bake-off.md`
- **Learning Journey.** Can someone apply what they learned after the prompts disappear? `recipes/learning-journey.md`
- **Assumption Audit.** What must users notice, understand, value or do for this idea to work? `recipes/assumption-audit.md`
- **Feedback Diagnosis.** Someone reported a problem or requested a fix. What actually needs changing? `recipes/feedback-diagnosis.md`
