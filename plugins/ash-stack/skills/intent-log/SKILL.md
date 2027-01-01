---
name: intent-log
description: Keep a running log of what the user wants across a project, and read it back. Use when work spans many messages or sessions, or when the user changes direction; skip for one-step tasks.
---

# Intent Log

Use this to keep the user's intent in one place. Do not rely on memory of the chat. Use [Gap Finder](../gap-finder/SKILL.md) when the agent has already misread the intent.

The log is one append-only file, `.ash/intent.md`. Do not commit it. Add `.ash/` to `.gitignore` if it is missing.

Start a new log with the original job, audience and signs of success. Distinguish user requirements from agent choices. Keep earlier decisions and their reasons.

1. **Add a line when intent appears or changes.** Format: `date | intent | source | status`. The source points to the user's own words (a quote or message). Do not paraphrase it. Status is `active`, `done`, or `superseded`. A "do not touch X" or "leave X as is" instruction is a `guardrail` line. It stays active until the user lifts it, and a handoff restates every active guardrail.
2. **Never edit an old line.** Record a change on a new line. Name the entry it supersedes.
3. **Read the log back at the start of work and after a change of direction.** Check the next step against the active lines before you act.
4. **Record corrections.** Use [Oops Log](../oops-log/SKILL.md) for agent mistakes and recurring errors. Use Tripwire Maker at close to review executable enforcement; one serious correction can be enough.

Return a read-back of at most 5 bullets: active intents, the latest change, and anything that conflicts. Say when the log is empty.
