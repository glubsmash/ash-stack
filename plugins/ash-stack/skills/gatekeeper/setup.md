# Gatekeeper Setup

Use this when the project owner asks to create or change the Gatekeeper policy. Only the owner sets the policy.

1. **Read what exists.** Read `.gatekeeper/policy.json`, AGENTS.md, CLAUDE.md, the PR template and the recipes in the [Recipe Book](../recipe-book/SKILL.md). For a new policy, start from [the example](example-policy.json).
2. **Map the repo.** List the main folders and the kinds of change the team makes. Propose 4 to 6 categories. Fewer categories cause less gate fatigue.
3. **Ask the owner, one category at a time:**
   - the name, description and file `paths`
   - the steps, as skills or recipes, each with a one-line `why`
   - `"spec": true` if an agent PR needs a spec issue
   - `"signoff": true` if the owner must approve the PR
4. **Set the defaults.** Ask for `defaultCategory` (recommend the strictest common category) and `protectedBranches`. Ask for the team's `roles` for specs, each with a unique story prefix. Offer the [Spec Builder defaults](../spec-builder/template.md#default-roles).
5. **Show the result.** Show the full policy and a diff of any change. Write it only when the owner approves.
6. **Update AGENTS.md.** Add or replace only the block between `<!-- gatekeeper:start -->` and `<!-- gatekeeper:end -->`:

   ```
   <!-- gatekeeper:start -->
   Before work that will end in a PR, use the Gatekeeper skill with `.gatekeeper/policy.json`.
   Propose a category, get confirmation, and run that category's steps.
   Fill the Gatekeeper section of the PR. Do not mark a step done that did not run.
   <!-- gatekeeper:end -->
   ```

   If CLAUDE.md exists and lacks `@AGENTS.md`, add that line. If AGENTS.md lacks a Verification environments block, propose one in the [Spec Builder format](../spec-builder/template.md#verification-environments).
7. **Protect the policy.** Recommend a CODEOWNERS line for `.gatekeeper/` that names the owner. Add it only when the owner approves.

Installing the CI check is out of scope for now. See [check rules](check.md).
