# Correction workflow

Run `python3 /path/to/ash-stack/plugins/ash-stack/tools/ash_stack.py` from the project root. Python 3 and Git are required. Set a shell variable `ASH` to that script path for the examples below. The tool makes no network requests. The optional Codex hooks below require separate trust and project opt-in.

## Capture and review

For each recognized mistake, correction, or recurring error, provide a JSON object on standard input. If a required fact is not established, write `unknown` rather than guessing:

```sh
python3 "$ASH" capture <<'JSON'
{"work_item":"issue-42","type":"incorrect_assumption","source":"user_correction","assumption":"Coordinates are integers","requirement":"Half units are allowed","failure":"Placement rounded coordinates","resolution":"Preserve precision","status":"resolved","evidence":"issue-42 acceptance criterion and placement test"}
JSON
python3 "$ASH" list issue-42
```

Use a stable issue, PR, or sprint identifier shared by participating agents. `list` matches it exactly. Name related IDs in `evidence`; create another event for a later occurrence or resolution, including when the cause is unknown. Events use independent random IDs and exclusive file creation. They live in the Git common directory, so linked worktrees share them without merge conflicts. This is local storage, not a backup or a team-wide database. Deleting the repository's Git storage deletes these events. Separate clones do not share them.

Do not capture secrets, raw messages, or unnecessary personal information. File permissions and the local machine's access policy still apply. Inspect and sanitize a separately prepared JSON file before running `python3 "$ASH" publish reviewed.json`. It must contain the same fields as capture plus `reviewed_by`. Publication creates a new file in `.ash-stack/corrections/`; inspect the result and Git diff before committing it. It never copies the raw event automatically. Use references to evidence appropriate for the repository's audience; do not publish private paths, secrets, or transcripts. A reviewer must decide whether a record is fit to share. The tool cannot detect sensitive content or establish consent.

## Opt into Codex correction candidates

The plugin uses a Codex compatibility manifest for its `UserPromptSubmit` and `Stop` hooks. Codex currently skips these hooks when a portable root `plugin.json` is present; see [upstream issue 47925](https://github.com/openai/codex/issues/47925). Refresh the plugin and trust its hook definition in Codex. Hook scripts must be present in the execution environment. Enable candidates per project by creating `.ash-stack/oops-hooks.json` at the Git worktree root:

```json
{"enabled": true, "work_item": "issue-42"}
```

Choose a stable work-item ID and update it when the active work changes. Remove the file or set `enabled` to `false` to stop new candidates and end-of-turn checks. This configuration is in the project, so review it before committing. Other worktrees can use their own configuration.

A prompt hook checks for a small set of English correction phrases. A match creates one local candidate per session and turn, under the Git common directory at `ash-stack/candidates/`. The candidate records the work item, session and turn IDs, and a generated ID. It does **not** save the prompt, a transcript, or tool output. The hook supplies candidate IDs to the agent as context. Matching is only a lead: quotes and changed requirements can match, while corrections with different wording can be missed. It does not detect agent mistakes or tool failures automatically.

For each candidate, the agent uses the conversation to decide whether it is a correction. If so, it captures a normal Oops Log event, then runs:

```sh
python3 /path/to/ash-stack/plugins/ash-stack/hooks/oops_hook.py resolve CANDIDATE_ID recorded EVENT_ID
```

To dismiss a false positive, use `resolve CANDIDATE_ID dismissed`. A recorded event must exist and belong to the candidate's work item. To find pending candidates across sessions, run `python3 /path/to/ash-stack/plugins/ash-stack/hooks/oops_hook.py list issue-42`. Leave uncertain candidates pending. IDs and decisions are local; review and publication remain separate. A candidate stores no prompt text, so a later reviewer may lack context after a session ends.

At the first `Stop` for a turn with a pending candidate, the hook requests one review pass. It does not repeat that request when Codex reports `stop_hook_active`. Unresolved candidates remain local for later review. Hooks can be skipped when not trusted, disabled, interrupted, or unsupported by the surface; they do not guarantee capture. This first slice is for Codex, not Claude Code.

## Opt into a shared check

The first shared mechanism, `forbid-literal@1`, checks UTF-8 files for an exact, case-sensitive literal. It is useful only where literal matching represents the actual invariant; it is not a parser or a semantic code analyzer. Pin the ash-stack source to a release or commit in your project and invoke that pinned script in your usual test command or CI. Nothing runs automatically.

Create `.ash-stack/guardrails.json` (paths are relative to the project root):

```json
{
  "version": 1,
  "checks": [{
    "id": "no-rounded-placement",
    "mechanism": "forbid-literal@1",
    "literal": "round_coordinate(",
    "paths": ["src/**/*.py"],
    "broken_fixture": "tests/guardrails/placement-broken.txt",
    "valid_fixture": "tests/guardrails/placement-valid.txt"
  }]
}
```

The broken fixture must reproduce the actual mistake and contain the literal. The valid fixture must show legitimate behavior and not contain it. Review both for representative meaning: the tool can check their outcomes, not whether they are faithful. Keep fixtures outside the checked paths. `python3 "$ASH" check` runs the fixture proof and configured checks; it exits nonzero on a failed proof, match, missing file, unknown version, or empty match set. Run it in CI if the project chooses enforcement. A green result covers only the configured literal and files.

Before promoting a mechanism to ash-stack, obtain user approval, remove project-specific assumptions and private evidence, document its limits and version, and prove it rejects the observed mistake and accepts valid examples. Each adopting project chooses its own parameters and pinned version. Do not turn a project decision into a global default.
