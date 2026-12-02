# Gatekeeper Check Rules

This file specifies the CI check. The check is not built yet. It reads the PR description and the policy, and it does not judge the quality of evidence.

## PR section

Put this section after the `pr` skill's sections or the PR template:

```markdown
## Gatekeeper
Category: feature
Agent: yes
Spec: #123
Door: two-way
Blast radius: module
- [x] in-my-words: Reading confirmed by @dev
- [x] scoped-change: Touched only src/search/
- [ ] journey-verifier: skip: Covered by the existing e2e test
- [x] spec-match: 4 of 4 acceptance checks met
Extra: mattpocock-skills:tdd
```

- `Agent` is `yes` when an agent wrote any of the changes, else `no`.
- `Spec` appears when the PR needs a spec: `Agent: yes` and the category has `"spec": true`.
- `Door` is `one-way` or `two-way`. `Blast radius` is `local`, `module` or `wide`.
- Each step from the policy has one line, in policy order. A recipe step uses the recipe name.
- When the PR needs a spec, the last line is `spec-match`. Use [Evidence Mapper](../evidence-mapper/SKILL.md) to mark each acceptance check in the issue as met or unproven.

## Rules

The check runs on PRs into a `protectedBranches` branch. On other branches, it reports and does not block.

| Rule | Fails when |
|---|---|
| Category | The category is missing or is not in the policy. |
| Steps | A policy step is missing, or an unchecked step has no `skip:` reason. |
| Paths | A changed file matches none of the category's `paths`. The owner can approve the mismatch. |
| Agent | `Agent` is missing, or it says `no` and a commit has an AI co-author trailer or a bot author. |
| Spec | The PR needs a spec and `Spec` is missing, the issue does not exist, or the spec is not ready: a stage is unticked or a decision sub-issue is open. |
| Spec match | The PR needs a spec and `spec-match` is missing or unchecked. |
| Sign-off | The category has `"signoff": true` and the owner has not approved the PR. |
| Merge danger | `one-way` with `wide` and the owner has not approved the PR. |

A note, not a failure: `two-way` with `wide`, or `one-way` with `local` or `module`.

The `gatekeeper-skip` label passes every rule. Only the owner applies it. The check reports that it was skipped.

