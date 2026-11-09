---
name: evidence-mapper
description: Map important claims to evidence that can support them. Use when planning verification, assessing results, or when a work claim needs substantiation; match checks to relevant conditions and state what remains uncertain.
---

# Evidence Mapper

Use this when an important outcome claim needs support: planning verification, reviewing evidence, reading results, or writing a completion report. During broader work, notice evidence gaps and do a light pass when it would materially improve confidence. Do not slow simple tasks that have no claim to check.

1. Identify the important claims in the request, acceptance conditions, or result. State each in concrete terms so evidence can support, weaken, or bound it.
2. For each claim, choose the smallest evidence set that could support it under the conditions that matter. Match evidence to the claim: logs or tests support an internal mechanism; a claim about what someone sees or experiences needs evidence of that experience.
3. Inspect available evidence. Run focused checks when verification is part of the task. Record source, conditions, and result. Do not let a proxy support a broader claim than it can.
4. Mark each claim supported, partly supported, or not established.
5. If a claim stays open, pick the next check by how well it can settle the claim and its setup and repeat cost; consider live inspection or normal human use with passive capture. Automated, captured and human evidence may together support one claim under the same conditions.
6. Keep failed tests failed and report harness limits separately. Do not waive an explicitly required automated gate or invent acceptance conditions.
7. If a check fails or shows unexplained behavior, pass it to diagnostic work. Do not expand into a full root-cause investigation.

When a claim needs a journey test whose setup or outcome depends on variable conditions, use [Journey Verifier](../journey-verifier/SKILL.md) to design the scenario before collecting evidence.

**Example.** Claim: "Submitting the request shows the user a confirmation."
- A service acceptance event supports that the request was accepted; it does not show what appeared in the interface.
- Seeing the confirmation in the real submission flow supports the claim for that path only, not other routes or channels.

Return a compact claim-to-evidence map: what the results support, what remains uncertain, and the next useful check. Do not equate a passing check count with proof of every claim.
