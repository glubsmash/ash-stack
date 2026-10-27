---
name: evidence-mapper
description: Map important claims to evidence that can support them. Use when planning verification, assessing results, or when a work claim needs substantiation; match checks to relevant conditions and state what remains uncertain.
---

# Evidence Mapper

Apply this whenever an important outcome claim needs support—while planning verification, reviewing existing evidence, interpreting results, or preparing a completion report. Notice evidence gaps during broader work and use a light pass when it would materially improve confidence. Keep simple tasks moving when no meaningful claim needs checking.

1. Identify the important claims in the request, acceptance conditions, or observed result. State each in concrete terms so evidence can support, weaken, or bound it.
2. For each claim, choose the smallest evidence set that could support it under the conditions that matter. Match evidence to the claim: internal logs or tests can support an internal mechanism, while a claim about what someone sees or experiences needs evidence of that experience.
3. Inspect available evidence. Run focused checks when verification is part of the task. Record the source, relevant conditions, and result; do not let a proxy support a broader claim than it can.
4. Mark each claim as supported, partly supported, or not established. If a claim remains open, choose the next check by its ability to resolve it and its setup/repeat cost, considering live inspection or normal human use with passive capture. Sufficient automated, captured and human evidence may jointly support the same claim and conditions. Keep failed tests failed and report harness limits separately; do not waive an explicitly required automated gate or invent new acceptance conditions.
5. If a check fails or reveals an unexplained behavior, pass the issue to diagnostic work rather than expanding into a full root-cause investigation.

When a claim needs a journey test whose setup or outcome depends on variable conditions, use [Journey Verifier](../journey-verifier/SKILL.md) to design the scenario before collecting evidence.

**Example**

Claim: “Submitting the request shows the user a confirmation.”

- A service acceptance event supports that the request was accepted; it does not establish what appeared in the user interface.
- Observing the confirmation in the actual submission flow supports the visible-response claim for that path. It does not cover other routes or channels.

Return a compact claim-to-evidence map. Report what the results support, what remains uncertain, and the next useful check. Do not equate a passing check count with proof of every claim.
