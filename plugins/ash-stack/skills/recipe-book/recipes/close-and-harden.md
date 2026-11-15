# Close and Harden
**When:** An issue, PR, sprint, or project is closing and the user wants to turn corrections into checks.
**Steps:**
1. `correction-ledger`: the scoped corrections, their evidence, and unresolved items.
2. `guardrail-harvest`: candidates, user decisions, implemented checks, and proof against broken and valid examples.
3. `evidence-mapper`: supported outcomes and remaining limits.
**Stop:** Approved checks are verified or blockers are reported. Report deferred candidates and unresolved corrections.
**Guardrails:** Preserve private raw events. Do not publish records or promote checks without review. Do not merge without authorization.
