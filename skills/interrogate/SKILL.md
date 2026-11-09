---
name: interrogate
description: Attack a claim, or a claim that something is verified, in separate rounds until it holds or breaks. Use when a result is about to be trusted or reported done; skip for plans with no code or artifact behind them.
---

# Interrogate

Use this to try to break a claim. [Evidence Mapper](../evidence-mapper/SKILL.md) finds support for a claim. Interrogate looks for proof against it.

1. **State the claim and its intent.** Write the claim in one sentence, with the outcome it must give. If the intent is unclear, ask the user.
2. **Run separate rounds.** Each round uses a new angle, for example edge input, other conditions, order of events, or a stale check. Do not repeat an earlier angle. Where possible, use a reviewer other than the author of the work.
3. **Keep a finding only if a run proves it.** Proof is a failing test, a repro, or command output that breaks the intent. Style, naming and "future risk" are not findings. Merge findings with the same root cause.
4. **Re-run each finding's exact command** before you report it. Drop it if the failure does not show.
5. **Report only.** Do not fix anything.

Return the surviving findings, each with its proof command and result. Add a count of dropped findings with the reason for each. "No findings" is a valid result; state the angles tried.
