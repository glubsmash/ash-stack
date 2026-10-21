---
name: impact-mapper
description: Map consequential effects of a proposed change across related rules, roles, workflows, or components. Use when a local decision could alter connected behavior or constraints; skip isolated changes.
---

# Impact Mapper

Use this when a proposed change could affect connected behavior, rules, exceptions, or established commitments.

- Start from the change. Inspect available sources before asking for facts; distinguish confirmed information, assumptions, and open decisions. Point to sources where practical. Follow known source precedence; surface conflicting evidence when it could change the decision and precedence is unclear.
- Trace relationships only as far as they could affect an outcome, constraint, owner, exception, or decision. Include ownership and precedence when relevant. Stop when further links add no consequential effect; do not map the whole architecture.
- Show the impact compactly. Prefer a graph or diagram for branching or overlapping relationships, ownership, and overrides. For a simple path, use the form: change → relationship → consequence. Note preserved behavior, conflicts, uncertainty, or decisions where they matter.
- Test the map with a few contrasting scenarios. Raise only conflicts or gaps that could change the outcome. Recommend a response and explain its tradeoff; leave policy decisions to the user.
- When the need appears inside broader work, map only the relevant slice and keep simple work moving.

Return a concise impact map and the consequential decisions it exposes. This prepares decisions; it is not an exhaustive system inventory or implementation plan.
