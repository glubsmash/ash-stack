---
name: clip-proof
description: Record a short, small clip of one flow, mechanic or interaction so the user can review it, then delete the clip after review. Use when a screenshot cannot show the behavior, such as movement, timing or a sequence of steps; skip when a still image or a log shows it.
---

# Clip Proof

Use this to give the user a short clip of one flow. The clip is temporary. It is deleted once the review is done.

1. **Name the flow.** Write one sentence: the start state, the actions, the expected end. Take it from the issue or the design, not from the code.
2. **Record only that flow.** Start at the setup and stop at the end. Use the project's own capture method. Keep it as short as the flow allows.
3. **Make the file as small as it can be.** Use the lowest resolution and frame rate that still show the behavior, no audio unless the sound is the point, and a strong compression setting. If the clip is large, record again smaller. Do not trade away what the user must see.
4. **Store it where the project keeps temporary evidence.** If the project names no place, use `.ash/clips/`. Name each file for its flow. Check that the folder is ignored by version control. If it is not, add it to `.git/info/exclude`. Never put a clip in a tracked path.
5. **Hand it over.** Show the clip inline in the chat if the interface can. Otherwise give the path. Add the length, the size, and what to watch for, with timestamps for the key moments. State what the clip does not show.
6. **Wait for the review.** Delete the clips and the folder only after the user says the review is done. Never delete on a timer. If the user wants to keep one, move it where they say first.
7. **Report the cleanup.** List what was deleted. If the session must end before the review, state where the files are. [Spring Clean](../spring-clean/SKILL.md) will find any that remain.

Return the clip details, then the cleanup report. Write in the [style note](../../STYLE.md) style.
