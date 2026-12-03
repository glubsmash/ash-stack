# Domain Design

**When:** Define a gameplay feature, develop a spec, or prepare an implementation issue where behavior, interactions, or responsibilities still need to be worked out.

**Outcome:** A reviewable design in the form and location the user asked for, with enough detail to make the intended experience, decisions, implementation direction, and remaining uncertainties clear.

**Steps:**

1. **Establish the intent.** Identify the player-facing goal, requested deliverables, scope, accepted decisions, and behavior to preserve. Inspect the issue, existing documentation, and relevant game context. Mark what is stated, inferred, and still open. Use `in-my-words` when a shared reading is needed before proceeding.
2. **Explore the experience.** Use `scene-check` to play out the main scene and the variations that could change the intended outcome. Where the order, timing, or reveal matters to the experience, use `beat-planner` to describe what each meaningful beat communicates.
3. **Settle consequential decisions.** Use existing evidence and accepted decisions first. Group related unresolved choices and explain their player-facing effects. Ask the user when the answer would change the intended behavior, scope, or a significant tradeoff. Record decisions and leave unresolved matters visible.
4. **Model the behavior.** Use `derive-rules` for the states, actions, and rules needed to explain the feature. Use `impact-mapper` where the change affects connected behavior. Keep the model proportional to the feature; mark planned behavior separately from observed behavior.
5. **Connect the design to the game.** Use `domain-contract` to identify existing owners, operations, interactions, and likely changes. Trace the relevant existing systems far enough to explain what can be reused, what may need to change, and what still needs investigation. Use `touch-plan` to say how each existing owner and authored asset will be changed.
6. **Plan observable checks.** Use `test-scenario` to describe the setup, action, expected outcome, and meaningful failures for representative scenarios. During design, skip running scenarios that require an unbuilt feature and mark runtime evidence pending.
7. **Choose the clearest representation.** Use prose, a diagram, a storyboard, or a combination according to what the design needs. Follow an explicit request for a representation. Where no format was specified, choose one that helps the user inspect important sequences, branches, or spatial relationships. See **Choose a representation** below.
8. **Assemble and check the deliverable.** Use the user's requested format. Cover the intended experience, agreed rules, relevant variations, existing-system map, implementation direction, observable checks, open decisions, and deferred scope. Mark any item that cannot yet be resolved. Read the complete draft against the original request before describing it as finished; use **Check the draft** below.

**Stop:** The requested design or issue is delivered in the agreed location, with open decisions and unverified behavior clearly marked.

**Guardrails:** Preserve accepted decisions and the user's requested scope. Do not change game code while defining the design unless the user also requested implementation. Follow the user's authorization for publishing or changing issue status. A decision on one question does not by itself approve the full design.

## Check the draft

Before reporting the design as complete, check it against the original request:

- Can the reader follow the intended player experience from its trigger through its meaningful outcome?
- Are agreed behavior, proposed behavior, assumptions, and open decisions distinguishable?
- Are the variations, interruptions, and recovery paths that could change the outcome addressed or explicitly left open?
- Does the implementation direction identify the existing systems involved, what they already do, and what may need to change?
- Do the acceptance scenarios describe observable outcomes rather than only internal events or flags?
- Are requested artifacts and formats present?
- Does the draft state what remains unverified or deferred?

If a gap matters to the requested outcome, investigate it, ask for a decision, or mark it open. Do not call the complete design approved merely because individual questions were answered.

## Choose a representation

Use the representation that makes the important behavior easiest to inspect. Combine formats when they answer different questions.

- Use ordered prose for a straightforward sequence.
- Use a flow or state diagram when branches, transitions, or recovery paths are hard to follow in prose.
- Use a spatial diagram when positions, reachability, or movement change the outcome.
- Use a storyboard or comic when expression, timing, anticipation, or what the player notices is central to understanding the experience.
- Use a table when comparing conditions, responsibilities, or outcomes is the clearest way to expose differences.

Honor a requested format. Otherwise infer from the design and produce the smallest useful representation within the task's scope. If a visual would materially help but a creative choice would change the intended experience, present the choice or mark the visual as illustrative.

A visual supports the spec; it does not replace precise rules where the exact behavior matters.
