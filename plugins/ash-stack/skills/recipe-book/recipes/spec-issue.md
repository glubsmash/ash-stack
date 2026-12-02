# Spec Issue
**When:** Work needs a spec before a PR, such as "write the spec for X" or Gatekeeper finds no spec issue.
**Steps:**
1. `in-my-words`: the agent's reading of the goal, the scope, and what is out of scope.
2. `gap-finder`: each point marked explicit or inferred, and the user's corrections.
3. `evidence-mapper`: what is known about the current behavior, with sources.
4. `what-am-i-saying`: a title, the goal, the out-of-scope list, and numbered acceptance checks that a person can verify.
**Stop:** A draft issue the user has read. It has a `## Acceptance` section with numbered checks.
**Guardrails:** Create the issue only when the user says so. A spec describes the outcome, not the implementation.
