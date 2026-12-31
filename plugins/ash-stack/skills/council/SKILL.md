---
name: council
description: Improve one piece of work round by round, with blind judges from different model providers, until it meets the owner's bar or stops improving. Use when the user says "council", "hill climb", "score this" or "get this to a 9"; skip to break one claim (use Interrogate) or to see how users react (use Persona Test).
---

# Council

The owner chooses the hill. The judges only say how high the work is.

1. **Set the hill.** Write who the work is for, what they need, 3 to 5 criteria, what must not change, and a strong example to compare against. Default to a bar of 9/10 and 5 rounds. Get the owner's OK. Before each round, run the tests and other measurable checks.
2. **Judge blind.** Each round, start three new read-only judges from different providers, or the models the user names. Send each the same brief: the audience, the criteria, and the current version, best version and example under shuffled labels. Hide the bar, the round, past scores and which item is ours. Ask for a score per criterion, evidence for each lost point, and a ranking. If a provider is missing, say so. Never play a judge or invent a score.
3. **Keep the best.** The first version starts as the best. A new version replaces it only if its checks pass and most judges rank it higher. Otherwise, return to the best.
4. **Climb.** Wait for every judge. Confirm each finding in the work itself. Fix the confirmed problem that most hurts the person it is for. Reject changes that only chase points or widen the scope. Show the owner what changed. Their taste beats the scores.
5. **Stop** when every judge gives the best version the bar on every criterion, two rounds bring no better version, the rounds run out, or the owner stops.

For "score this", run one round and change nothing.

Return the best version, each judge's lowest score per round, rejected findings, and why you stopped. Scores are opinions, not proof that people can use it. Write in the [style note](../../STYLE.md) style.
