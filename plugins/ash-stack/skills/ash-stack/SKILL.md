---
name: ash-stack
description: Choose an ash-stack skill when the user asks to route a task through ash-stack, wants help picking a workflow, or the situation is unclear. Also routes game work to the ash-stack-games plugin.
---

# Ash Stack

Match the situation to one skill, read it, and follow it within the user's scope. Use more than one only if each adds value. If several fit, start with the one that settles the biggest unknown. Do simple work directly.

| Situation | Skill |
|---|---|
| Work that will end in a PR, in a repo with a Gatekeeper policy | [Gatekeeper](../gatekeeper/SKILL.md) |
| Work needs a spec, or a spec issue needs building out | [Spec Builder](../spec-builder/SKILL.md) |
| Someone wants to review how an idea looks, or see its parts and stages, before the spec | [Previs](../previs/SKILL.md) |
| An idea could go several ways and needs rough options to pick from | [Thumbnails](../thumbnails/SKILL.md) |
| Someone wants to know what the finished experience would be like, or to try a way of doing something before it exists | [Paper Prototype](../paper-prototype/SKILL.md) |
| Rough question or prompt, not yet sent | [What Am I Saying](../what-am-i-saying/SKILL.md) |
| Task is unclear, large or easy to misread | [In My Words](../in-my-words/SKILL.md) |
| An agent mistake, recurring error, or correction needs recording | [Oops Log](../oops-log/SKILL.md) |
| Corrections need review for executable checks | [Tripwire Maker](../tripwire-maker/SKILL.md) |
| Agent misread what I meant | [Gap Finder](../gap-finder/SKILL.md) |
| Intent spans many messages or sessions | [Intent Log](../intent-log/SKILL.md) |
| A change will touch an existing system or an authored asset, before any edit | [Touch Plan](../touch-plan/SKILL.md) |
| A change may affect connected things | [Impact Mapper](../impact-mapper/SKILL.md) |
| Review usability, compare designs, test a proposal or learning, audit assumptions or diagnose feedback | [Recipe Book](../recipe-book/SKILL.md) |
| A reader, player or user might interpret something differently than intended | [Persona Test](../persona-test/SKILL.md) |
| A result lacks context to show what happened | [Human Mode](../human-mode/SKILL.md) |
| A claim needs support | [Evidence Mapper](../evidence-mapper/SKILL.md) |
| A claim must survive an attack | [Interrogate](../interrogate/SKILL.md) |
| A sustained review needs retained approvals and independent audits | [Deep Council](../deep-council/SKILL.md) |
| A council may be pursuing the wrong goal or asking for the wrong evidence | [Council Audit](../council-audit/SKILL.md) |
| Work needs a score or a short hill climb | [Council](../council/SKILL.md) |
| A check depends on timing or choices | [Journey Verifier](../journey-verifier/SKILL.md) |
| Pacing or order changes the effect | [Beat Planner](../beat-planner/SKILL.md) |
| The details improve, but the whole result may have lost its way | [Big Picture](../big-picture/SKILL.md) |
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
| Thinking through a problem from first principles before coding, and communicating the proposal | [Problem Lab](../problem-lab/SKILL.md) |

**Game work.** If the task is about a game system, mechanic, scene or its tests, use the `ash-stack-games` skills: `scene-check`, `derive-rules`, `domain-contract`, `apply-rules`, `test-scenario`, `test-lock`, `test-environment`, `asset-touch`. They can come from the installed plugin or from copies in the project. If neither has them, say so.

**Close calls**
- Human Mode observes what happened. Evidence Mapper assesses support. Journey Verifier designs the journey check.
- Evidence Mapper finds support. Interrogate tries to break.
- Interrogate attacks a claim and fixes nothing. Council scores the work and improves it. Persona Test simulates the people who use it.
- In My Words shows the agent's reading before it acts. Gap Finder repairs a misreading after it happened. What Am I Saying sharpens the user's draft.
- Big Picture checks the result against the original job. Council Audit checks the review. Workflow Reset changes the approach.
- Impact Mapper traces effects of a change. Gap Finder checks what was meant.
- Touch Plan says how the change is made. Impact Mapper says what it affects.
- Illustrate explains. Picture It makes the image. Mum Mode sets the audience.
- Previs plans a pack of visuals for a feature and gets the owner's review. Illustrate, Picture It and Clip Proof each make one visual.
- Thumbnails chooses a direction. Paper Prototype tries one by using it. Previs shows it for review.
- Paper Prototype makes the thing to try. Persona Test supplies simulated people to try it.
- Mum Mode and Illustrate explain. Teach Back teaches and tests until the user masters it.
- Journey Verifier checks the flow. Clip Proof shows it.
- This router picks one skill. Recipe Book runs a saved path through several. Gatekeeper picks the path from the project's policy.
- Ashlop cleans text. What Am I Saying sharpens the idea.
