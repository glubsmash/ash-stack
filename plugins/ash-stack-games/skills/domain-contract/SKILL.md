---
name: domain-contract
description: Turn agreed gameplay rules into state ownership, allowed operations, existing-system changes, and verification checks. Use when planning how game code will enforce the rules.
---

# Domain Contract

Start with agreed gameplay rules and known effects on connected systems. Use [Derive Rules](../derive-rules/SKILL.md) if the behavior still needs to be worked out.

1. **Inspect the current game.** Trace the relevant behavior through code, graphs, assets, documentation, or runtime evidence as appropriate. Identify who holds and changes the state today. Distinguish behavior observed in play from behavior inferred from source.
2. **Map the affected systems.** For each system that materially participates in the proposed behavior, record:

   - what it does today, with a source or evidence;
   - what the proposed behavior needs from it;
   - whether it can be reused, may need to change, or needs further investigation; and
   - any uncertainty that could alter the design.

   Trace far enough to explain the relevant handoffs and downstream effects. Do not present a possible implementation as an agreed decision.
3. **Name the owners.** Give each piece of state one owner. Group state under one owner when it must change together to preserve an agreed rule. Reuse an existing owner where it can enforce the rule. Define a new aggregate only where the rule needs it.
4. **Define allowed operations.** For each consequential operation, name its inputs, when it can run, what it changes, and how it rejects or recovers from an invalid request. Show how callers reach the owner.
5. **Map interactions.** Name dependencies and who requests or reports each change. Describe ordering, interruption, handoff, and recovery when they affect an agreed rule. Identify conflicts with existing behavior and decisions that still need the user's input.
6. **Map rules to checks.** Choose the smallest enforcement that fits, such as a type, controlled operation, state machine, or module boundary. Name an observable check for each consequential rule. Mark checks that require the game to run and any evidence still pending.

Return:

- the existing-system map and its evidence;
- the proposed ownership and operations;
- dependencies, handoffs, and likely changes;
- checks and their evidence status; and
- open decisions with their tradeoffs.

Present the contract in the requested design or implementation artifact. Ask for approval before implementation when approval is needed or the user requested a design review. Keep game code unchanged when the task is design only. Use [Apply Rules](../apply-rules/SKILL.md) to check an implementation against agreed rules.
