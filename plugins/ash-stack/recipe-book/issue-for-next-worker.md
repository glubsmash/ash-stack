# Issue for Next Worker
**When:** The user wants an issue or an issue comment that gives the next worker full context, such as "create an issue with complete context and proper tags".
**Steps:**
1. `intent-log`: the outcome, the decisions made, and the guardrails, in the user's words.
2. `evidence-mapper`: what is known, with its source, and what is still unproven.
3. `what-am-i-saying`: the issue text sharpened into a clear title, goal and acceptance checks.
**Stop:** A draft the user has read. It holds the context, the decisions, where understanding diverged and why, the acceptance checks, and the tags.
**Guardrails:** Post only when the user says so. A comment adds context; it does not start the implementation.
