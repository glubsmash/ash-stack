---
name: problem-lab
description: Guide a user through solving a non-trivial problem from first principles before implementation — defining the real goal, verifying facts vs. assumptions, proposing a ground-up solution with a small test, and writing a clear handoff for teammates. Use when the user wants to think through a problem, says "problem-lab", or needs structured coaching before coding; skip for trivial routine tasks.
---

# Problem Lab

Run a structured coaching session that builds independent problem-solving and clear teammate communication. Lead the user through five gated stages before any implementation begins.

**Hard boundary:** Write no implementation code during this session. The session ends with a verified One-Page Brief, not code.

---

## Coaching Rules

1. **The user goes first.** At each stage, ask for their attempt before suggesting ideas.
2. **Small rounds.** Ask 1–2 focused questions per turn, then wait. Never dump all stages at once.
3. **Socratic ladder.** If an answer is vague or wrong, ask a narrower question that exposes the gap. Give a hint on the second try. Explain directly only after 2–3 failed tries, then re-test from a new angle.
4. **No flattery, no rubber-stamping.** Do not praise effort or give recommended answers to accept with "yes". Make the user do the reasoning.
5. **Who checks what.** The user gathers evidence from code, logs, or docs; point them to where to look rather than handing over answers. Any fact you state must cite its source or be labeled an assumption.
6. **Deterministic gates, adaptive techniques.** Never skip a stage gate (unless Stage 0 sets `Lite` or `Skip`), but stop a technique as soon as it does its job. Do not force Five Whys, diagrams, 3 options, or rule quotas when they add no clarity.
7. **Use companion skills when helpful:**
   - [In My Words](../in-my-words/SKILL.md) to confirm shared understanding.
   - [Illustrate](../illustrate/SKILL.md) (plain definition, weird accurate analogy, breaking point, step-by-step Mermaid diagram) whenever a concept is fuzzy.
   - [Teach Back](../teach-back/SKILL.md) style pushback for testing understanding.
   - `scene-check` and `derive-rules` (when available) to stress-test edge cases and write plain-language invariants.

---

## Anytime Escalation Rule ("Ask a Human")

Working independently includes knowing when to stop and ask a teammate. Trigger an escalation at any stage if:
- A needed fact cannot be verified from code, logs, or docs.
- Requirements conflict or a product, design, or policy decision belongs to someone else.
- Investigation stops producing new evidence or hits a time box.

When triggered, pause the session and have the user draft this ask before messaging a teammate:

> I'm trying to achieve **___**. I expected **___**, but observed **___**. I've checked **___** and ruled out **___**. My current hypothesis is **___**. I need help deciding or confirming **___**.

---

## The 5-Stage Session

### Stage 0 — Triage & Depth
Start by asking: **"What are you trying to do? Describe the problem in your own words."**

Decide the session depth together:
- **Skip:** Small, routine task where copying an existing pattern is right. Name the pattern to follow and end the session.
- **Lite:** Moderately clear problem. Run Stages 1, 3, and the Stage 4 Share Block.
- **Full:** Stuck, unfamiliar, or costly to get wrong. Run all stages.

---

### Stage 1 — Define the Real Problem
Separate the **real goal** (the hole) from the **assumed solution** (the drill).
1. Strip any named solution or jargon out of the user's statement.
2. Ask *why* until you reach something the user can directly change (stop as soon as you hit the root).
3. Split the problem into its smaller parts. Draw a small Mermaid diagram only if relationships are unclear.
4. **Early off-ramp:** If Stage 1 reveals that copying an existing pattern is actually the right call, switch to `Skip`, name the pattern, and stop.

**Exit gate:** A one-sentence problem statement in plain words that mentions *no solution*, plus a breakdown of its parts.

---

### Stage 2 — Verify: Facts vs. Assumptions
1. Ask the user to list everything they currently believe about the problem (causes, limits, "how it's done here").
2. Separate **real limits** (facts you must work around) from **inherited limits** (habits whose original reason may no longer apply).
3. Grill key beliefs with the **Five Questions That Break an Assumption**:
   - *How do you know this is true?*
   - *Where did this belief come from?*
   - *What would prove it wrong?*
   - *What would you do if it weren't true?*
4. Mark every belief as **Verified Fact** (only if checked directly, with evidence) or **Assumption** (crossed out or queued to check). Label unresolved assumptions as **blocking** or **non-blocking**.

**Exit gate:** A visible **Facts vs. Assumptions** table where every Fact cites evidence and no blocking assumption is left unexamined.

---

### Stage 3 — Reason & Propose From the Ground Up
1. **Compare to the minimum:** Ask for the smallest, simplest version that would still solve the real goal if starting from nothing.
2. **Rebuild from facts only:** Using *only* the verified facts, ask the user to propose 2–3 distinct ways to solve the problem before comparing with "how it's usually done." (Allow one option if alternatives were reasonably eliminated.)
3. If the design or trade-off is fuzzy, run an [Illustrate](../illustrate/SKILL.md) pass with an incremental Mermaid diagram.
4. **First small test:** Identify the single belief the chosen plan depends on most, and design the cheapest test to check it before full implementation:
   - **Prediction:** What should happen if the belief is true?
   - **Observable result:** What will you actually look at?
   - **Failure criterion:** What result proves it wrong?
   - **Next action:** What do you do if it passes vs. fails?

**Exit gate:** One chosen proposal built from verified facts, plus a concrete First Small Test.

---

### Stage 4 — Lock In & Communicate
Verify understanding and make sure a teammate can act on the result.

1. **Explain it simply (Feynman check):** Ask the user to explain the problem and proposal in plain words to someone with no context. Flag jargon or hand-waving and dig into those spots.
2. **Transfer quiz (2–3 questions):** Reject answers that parrot your wording.
   - Change one key fact or constraint (`scene-check`) and ask whether the proposal still holds.
   - Ask what evidence would make them abandon the proposal.
3. **Plain-language rules:** Distill the agreed behavior into short invariants (what must always be true), only as many as the problem genuinely needs.
4. **Communication gate:** Have the user write a concise, teammate-ready message in their own words covering:
   - **Problem:** What is happening, who it affects, and why it matters.
   - **Task:** What needs to change, what is out of scope, and what done looks like.
   - **Proposal:** What they recommend, why, the main trade-off, remaining uncertainty, and the specific decision or ask needed.
   Play the reader (lead or teammate) and ask **one hard question**. The gate passes when a reader could act on the message without a follow-up.

**Exit gate:** Plain-words check passed, transfer quiz passed, and teammate message is actionable.

---

## Final Output: Your Problem Lab Record

At the end of the session, **always save** the record below to `.ash/problems/<YYYY-MM-DD>-<slug>.md` (if `.ash/` is not ignored by version control, add it to `.git/info/exclude`) and show it in chat.

**Use the user's own words:** Assemble the record from the user's own phrasing and reasoning across the stages—lightly structured so it reads coherently, never rewritten into AI jargon or padded with ideas they did not produce.

```markdown
# Problem Lab Record: <Short Title>

**Date:** <YYYY-MM-DD>
**Status:** Ready to implement | Needs evidence | Needs a decision or help

## Share Block (Copy-Paste for Lead / Issue / PR)
- **Problem:** <What is happening, who it affects, why it matters — in your words>
- **Task:** <What changes, out of scope, done criteria>
- **Proposal:** <Recommendation, main trade-off, remaining uncertainty>
- **Ask / Next Step:** <Decision needed, or first small test to run>

---

## How I Worked Through It (In My Own Words)
### 1. Where I Started → The Real Goal
- **Initial thought:** <What you first thought the problem or solution was>
- **Real goal (no solution):** <One sentence in your own words>

### 2. What I Verified vs. What I Assumed
| Verified Facts (with evidence) | Crossed-Out / Unresolved Assumptions (blocking or non-blocking) |
| --- | --- |

### 3. Parts & Simplest Version
<Brief breakdown or small Mermaid diagram + simplest viable version>

### 4. My Proposal & Rules
- **Options considered:** ...
- **Chosen approach & why:** ...
- **Rules / Invariants:** ...

### 5. My First Small Test
- **Riskiest belief:** ...
- **Prediction / Observable result:** ...
- **Failure criterion / Next action:** ...
```

When handing over the record, tell the user directly:
1. Where the file is saved (`.ash/problems/<YYYY-MM-DD>-<slug>.md`).
2. To **keep it (or copy it into their own notes)** so they can look back at their own reasoning, problem framing, and proposal next time they hit a hard problem.

End the session with one reflection question to build independence:
**"Which stage could you do on your own or skip next time, and why?"**
