---
name: what-am-i-saying
description: Sharpen a rough question, point or prompt before the user sends it. Use when the user shares a draft and wants it clearer or deeper, or says they are not sure how to put something; skip when an agent has already misread them (use Gap Finder).
---

# What Am I Saying

Use this before the user sends something. [Gap Finder](../gap-finder/SKILL.md) works after a misreading. This skill works before it. Do not do the task in the draft.

1. **Read it back.** In one sentence, say what the user seems to be saying.
2. **Name the type.** It is a question, a point, or a prompt. Sharpen it for that type.
3. **Check what is missing.** Look for the goal, who will read it, how the user will know it worked, the constraints, and what the user already knows. Fill each gap from context first.
4. **Sharpen.** Make the draft deeper, not longer. Add what an expert would add: the real goal, the key detail, the check for success. Cut the rest. Keep it no longer than the original unless it needs more.
5. **Ask only if the answer changes the result.** Ask at most 2 questions. Give each a default answer so a "yes" accepts it.

Return three parts: the read-back, the sharpened version, and the questions (if any). Keep the user's voice and their intent. Write in the [style note](../../STYLE.md) style.
