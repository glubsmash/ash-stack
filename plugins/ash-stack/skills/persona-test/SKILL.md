---
name: persona-test
description: Simulate how a user, player or reader interprets material, learns, chooses or abandons a task. Use for usability hypotheses, proposal feedback or comparisons when a blind first encounter matters.
---

# Persona Test

1. **Plan privately.** Follow the [researcher guide](researcher.md). Keep the question, expected behaviour, alternatives and stopping limit with the parent.
2. **Prepare a profile.** Reuse a versioned profile or spawn a fresh author with only [author instructions](profile-author.md) and audience context. Review assumptions before seeing results.
3. **Isolate each encounter.** Use a new subagent with `fork_turns="none"` for every participant and variant. Require an equivalent history-free launch elsewhere. Never use a default fork, shared transcript or parent roleplay. If unavailable, return the prepared materials and label the session unrun.
4. **Send only the [generated brief](scripts/persona.py).** Use a neutral agent name. The participant operates the interface when one exists. If it cannot, **stop and tell the owner** what blocks it. Fix that, or let the owner accept the parent as operator. An assisting parent performs only the requested actions, and relays only their visible results to the same participant, as text, images or both. Discard contaminated sessions.
5. **Compare evidence.** Validate the log. Report what the participant tried, believed and learned, including surprises and successes. Say who operated, on which model and reasoning effort, what the participant saw in pictures and what it never saw. Separate simulated reactions from observed product behaviour. Suggest a change and a human check for each important mismatch.

Use [Human Mode](../human-mode/SKILL.md) for observation and [Journey Verifier](../journey-verifier/SKILL.md) for reproducible checks.
