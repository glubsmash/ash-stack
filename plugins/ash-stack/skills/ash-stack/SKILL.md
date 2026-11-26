---
name: ash-stack
description: Choose an Ash Stack skill when requested, when the workflow is unclear, or for project orientation, handoffs, and issue or PR delivery. Offer Project Tree use for projects with a map. Route game work to ash-stack-games.
---

# Ash Stack

Match the situation to one skill, read it, and follow it within the user's scope. Use more than one only if each adds value. If several fit, start with the one that settles the biggest unknown. Do simple work directly.

**Project Tree.** At the start of project orientation, a handoff, or work that will produce or close an issue, PR, or other lasting project outcome, check for `.ash-stack/project-tree.json` at the project root or the map path named in the handoff. When a map exists, invoke `ash-stack-project-tree:project-tree` to offer its use alongside the selected workflow. Apply a choice the user has already given for this task. If the skill is unavailable, explain that and offer to read the map for context.

| Situation | Skill |
|---|---|
| Rough question or prompt, not yet sent | [What Am I Saying](../what-am-i-saying/SKILL.md) |
| Task is unclear, large or easy to misread | [In My Words](../in-my-words/SKILL.md) |
| An agent mistake, recurring error, or correction needs recording | [Oops Log](../oops-log/SKILL.md) |
| Corrections need review for executable checks | [Tripwire Maker](../tripwire-maker/SKILL.md) |
| Agent misread what I meant | [Gap Finder](../gap-finder/SKILL.md) |
| Intent spans many messages or sessions | [Intent Log](../intent-log/SKILL.md) |
| A change may affect connected things | [Impact Mapper](../impact-mapper/SKILL.md) |
| A result lacks context to show what happened | [Human Mode](../human-mode/SKILL.md) |
| A claim needs support | [Evidence Mapper](../evidence-mapper/SKILL.md) |
| A claim must survive an attack | [Interrogate](../interrogate/SKILL.md) |
| A check depends on timing or choices | [Journey Verifier](../journey-verifier/SKILL.md) |
| Pacing or order changes the effect | [Beat Planner](../beat-planner/SKILL.md) |
| Work is slow, costly or off course | [Workflow Reset](../workflow-reset/SKILL.md) |
| Moving work to a new chat | [Baton Pass](../baton-pass/SKILL.md) |
| Text is unclear or did not land | [Ashlop](../ashlop/SKILL.md) |
| An idea needs an analogy or diagram | [Illustrate](../illustrate/SKILL.md) |
| An idea needs a generated image | [Picture It](../picture-it/SKILL.md) |
| Explaining to a curious non-expert | [Mum Mode](../mum-mode/SKILL.md) |
| Old docs, fixtures or agent leftovers | [Spring Clean](../spring-clean/SKILL.md) |
| Defining a gameplay feature or spec, or another known workflow needing several skills | [Recipe Book](../recipe-book/SKILL.md) |
| Turning a workflow into a reusable recipe | [Create Recipe](../create-recipe/SKILL.md) |
| Showing a flow, mechanic or interaction as a short clip | [Clip Proof](../clip-proof/SKILL.md) |
| Learning a topic to mastery | [Teach Back](../teach-back/SKILL.md) |

**Game work.** If the task is about a game system, mechanic, scene or its tests, use the `ash-stack-games` plugin if it is installed: `scene-check`, `derive-rules`, `domain-contract`, `apply-rules`, `test-scenario`, `test-lock`, `test-environment`. If it is not installed, say so.

**Close calls**
- Human Mode observes what happened. Evidence Mapper assesses support. Journey Verifier designs the journey check.
- Evidence Mapper finds support. Interrogate tries to break.
- In My Words shows the agent's reading before it acts. Gap Finder repairs a misreading after it happened. What Am I Saying sharpens the user's draft.
- Impact Mapper traces effects of a change. Gap Finder checks what was meant.
- Illustrate explains. Picture It makes the image. Mum Mode sets the audience.
- Mum Mode and Illustrate explain. Teach Back teaches and tests until the user masters it.
- Journey Verifier checks the flow. Clip Proof shows it.
- This router picks one skill. Recipe Book runs a saved path through several.
- Ashlop cleans text. What Am I Saying sharpens the idea.
