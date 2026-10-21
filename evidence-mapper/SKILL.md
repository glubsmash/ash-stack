---
name: evidence-mapper
description: Map important claims to evidence that can support them. Use when planning verification, assessing results, or when a work claim needs substantiation; match checks to relevant conditions and state what remains uncertain.
---

# Evidence Mapper

Apply this whenever an important outcome claim needs support—while planning verification, reviewing existing evidence, interpreting results, or preparing a completion report. Notice evidence gaps during broader work and use a light pass when it would materially improve confidence. Keep simple tasks moving when no meaningful claim needs checking.

1. Identify the important claims in the request, acceptance conditions, or observed result. State each in concrete terms so evidence can support, weaken, or bound it.
2. For each claim, choose the smallest evidence set that could support it under the conditions that matter. Match evidence to the claim: internal logs or tests can support an internal mechanism, while a claim about what someone sees or experiences needs evidence of that experience.
3. Inspect available evidence. Run focused checks when verification is part of the task. Record the source, relevant conditions, and result; do not let a proxy support a broader claim than it can.
4. Mark each claim as supported, partly supported, or not established. State the evidence limit or uncertainty that matters. If the claim remains open, recommend the next check most likely to resolve it.
5. If a check fails or reveals an unexplained behavior, pass the issue to diagnostic work rather than expanding into a full root-cause investigation.

**Example**

Claim: “Submitting the request shows the user a confirmation.”

- A service acceptance event supports that the request was accepted; it does not establish what appeared in the user interface.
- Observing the confirmation in the actual submission flow supports the visible-response claim for that path. It does not cover other routes or channels.

Return a compact claim-to-evidence map. Report what the results support, what remains uncertain, and the next useful check. Do not equate a passing check count with proof of every claim.
