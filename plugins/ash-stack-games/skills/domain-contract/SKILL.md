---
name: domain-contract
description: Turn agreed gameplay rules into state ownership, allowed operations, and verification checks. Use when planning how game code will enforce the rules.
---

# Domain Contract

Start with agreed gameplay rules and known effects on connected systems. Use [Derive Rules](../derive-rules/SKILL.md) if the rules still need work.

1. **Inspect the game.** Find who holds and changes each state today. Reuse an existing owner where it can enforce the rules.
2. **Name one owner per state.** Group state under one owner when it must change together to keep a rule. Define an aggregate only where that rule needs it.
3. **Define allowed operations.** For each operation, name its inputs, when it can run, what it changes, and how it rejects invalid requests. Show how callers must go through the owner.
4. **Map interactions.** Name the dependencies and who requests or reports each change. Describe order, interruption, or recovery when they affect an agreed rule.
5. **Map rules to checks.** Pick the smallest enforcement that fits, such as a type, controlled operation, state machine, or module boundary. Name a check for each rule. Mark which checks need the game to run.

Return the ownership map, operations, dependencies, checks, and open decisions with their tradeoffs. Ask the user to approve the contract before implementation. Keep game code unchanged during design. Use [Apply Rules](../apply-rules/SKILL.md) when checking implementation against the rules.
