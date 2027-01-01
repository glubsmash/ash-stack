---
name: baton-pass
description: Transfer ongoing work to a new chat when the user requests a handoff or continuing context is unreliable. Settings are given when it is called.
---

# Baton Pass

Hand the work to a new chat so the next lead can continue without losing what matters.

**Settings.** Take these from the call: receiver model and effort, new chat or baton file only, handoff interval, notes to include. Ask once for anything missing. If unanswered, use the current agent's model and effort, 60 active minutes, and a new chat. Offer a handoff when the interval passes or context runs short.

1. **Write the baton.** Save it to `.ash/baton.md`. Do not commit it. Start with the user's original job and latest feedback. Use `.ash/intent.md` if it exists. Distinguish the user's decisions from the agent's choices. Say what someone tried, what you verified and what remains uncertain. Include guardrails, limits on further attempts and any temporary changes still in place. Give the next useful step and the evidence behind it. Link to details. Leave out the rest.
2. **Open the new chat** with a short prompt that points to the baton, within existing authorization. If the user chose file only, give the path instead. If the chat cannot be opened or cannot see the file, put the baton in the prompt.
3. **Confirm it started** and give the user the chat link or ID.

The receiver reads the baton first, checks it against the current state, then continues. It marks the baton done when the work closes.
