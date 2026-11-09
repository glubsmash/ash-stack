# Decision Batch
**When:** The agent has several decisions to put to the user, or the user says they cannot answer a list of questions.
**Steps:**
1. `in-my-words`: the problem these decisions serve, restated, so a wrong reading shows before any question is asked.
2. `ashlop`: each question written as a decision: what is asked, why it matters, what each option changes, and a recommended answer so "yes" accepts it.
3. `intent-log`: each answer recorded. A question the user could not answer is marked open, with the context they need.
**Stop:** Answers are recorded and every open question has its missing context named.
**Guardrails:** About 5 questions per round, in dependency order. Drop any question you can fill from context. Define any new term before the first question that uses it.
