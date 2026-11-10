# Orient
**When:** The user asks "where are we", "what's the status" or "what next".
**Steps:**
1. `intent-log`: a read-back of what is decided, what is active, and any guardrails. Say which kind of status this is: design, workflow or git. Read any file the user named first.
2. `workflow-reset`: a check that the pace and direction still fit the outcome. Skip it if nobody doubts either.
3. `ashlop`: the status in plain words, then one recommended next step.
**Stop:** The user picks the next step.
**Guardrails:** Report design or workflow status unless the user asks for git status.
