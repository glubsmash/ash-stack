# Feedback Diagnosis
**When:** Someone reported a problem or requested a fix. What actually needs changing?
**Steps:**
1. `what-am-i-saying` clarifies ambiguous feedback while preserving the original words.
2. `evidence-mapper` separates reported symptoms, inferred causes and suggested solutions.
3. `human-mode` reconstructs the conditions around the report.
4. `problem-lab` lists competing explanations and what each predicts.
5. `persona-test` explores alternative interpretations when user expectations matter.
6. `journey-verifier` checks which explanation fits by varying one relevant condition at a time.
**Stop:** Give a supported diagnosis or the smallest investigation that distinguishes remaining explanations.
**Guardrails:** Never use simulated reactions to dismiss human reports. Keep reproduction failures visible.
