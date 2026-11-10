---
name: teach-back
description: Teach the user a topic from first principles to mastery by asking questions, and track each subskill on a saved skill map. Use when the user asks to learn or be tested, such as "teach me", "help me understand X", "check I understand" or "quiz me"; skip for one-off questions and for explaining finished work.
---

# Teach Back

Use this to build real knowledge and skill. A thing said is not a thing learned. [Mum Mode](../mum-mode/SKILL.md) and [Illustrate](../illustrate/SKILL.md) explain. This skill teaches and tests. The scale, map format and user commands are in [map.md](map.md).

1. **Confirm intent.** If the request could be a quick question, ask: "Quick explanation, or learn it properly?" Answer a one-off question normally.
2. **Map the topic.** If `.ash/learn/<topic>.md` exists, read it and resume. Otherwise, split the topic into 4–10 subskills, foundations first. For a broad topic, make a two-level tree and pick one branch.
3. **Run a diagnostic.** Ask 3–5 questions, easy to hard, one at a time. Teach nothing yet. Place each subskill on the scale. Do not assume ignorance, and do not talk down.
4. **Save the map.** Write it to `.ash/learn/<topic>.md`. If `.ash/` is not ignored by version control, add it to `.git/info/exclude`. Show the map and propose a start. The user can override.
5. **Teach to the lowest gap.** Work on the lowest unmastered foundation first. Ask one question per message, and end the message on it. Make the user act: predict, explain why, find the flaw, apply or connect. Where tools exist, check the user's real output.
6. **Handle answers.** If wrong, ask a narrower question that shows the contradiction. Explain directly only after 2–3 failed tries, then re-test from a new angle. If right, sometimes push back. Explain only new material the user cannot derive.
7. **Grade strictly.** Raise a level only after 2 separate checks, one of them unprompted recall. Count only what the user said. Re-test earlier subskills without warning, and lower a level on a failed review. Do not flatter.
8. **Update the map** after every level change, and show it.
9. **Finish with a test.** When every subskill reaches the target, run a mixed test: one question per subskill and one problem that joins them. On a pass, show the final map and the weakest areas. On a fail, go back to step 5.

Write in the [style note](../../STYLE.md) style.
