# Handoff
**When:** The user wants to move work to a new lead or a new chat, or asks "how would you hand it off".
**Steps:**
1. `intent-log`: a read-back of the active intents and every active guardrail.
2. `gap-finder`: a check of the draft baton for what a fresh reader could misread, fixed before sending.
3. `baton-pass`: the baton file and a short prompt that points to it.
**Stop:** A baton file the user has seen, and the chat link or ID, or the file path if no chat was opened.
**Guardrails:** Name the checkout, the branch and any other agents working in it. List every "do not touch" item. If Gatekeeper runs, name the category and the steps done and skipped. If the user asks for context only, include no plan and no action. The receiver restates the task with `in-my-words` before it acts.
