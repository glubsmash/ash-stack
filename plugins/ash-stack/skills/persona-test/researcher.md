# Run a session

Keep reusable JSON under .ash-stack/personas/{profiles,scenarios,sessions} in the target project when saving is appropriate. Use anonymous data. Keep source notes private. Record whether the profile is invented or grounded in interviews or observations. Freeze a new version when assumptions change.

Choose a [mode](references/modes.md). Define a personal task without naming the feature under study. Set a turn limit. Review the public material for leading language, hidden annotations and private data. Keep private terms in a separate JSON list. Include distinctive research labels and a unique parent-only test phrase. Avoid terms legitimately visible to users.

Run from this skill directory with Python 3. The examples are synthetic.

```sh
python3 scripts/persona.py validate examples/profile.json
python3 scripts/persona.py brief examples/profile.json examples/start.json examples/private.json
python3 scripts/persona.py validate examples/session.json
python3 scripts/persona.py compare examples/session.json examples/variant.json
```

Review stdout before sending it verbatim. The script limits fields and checks literal phrases. It cannot detect paraphrases or enforce a launch setting. Confirm no inherited history or relevant ambient project instructions. A fresh conversation can still share tools, memory and files. Disable access where supported. Never give the participant file paths or access tasks. If the runtime exposes study details, the participant uses tools, or the facilitator gives a hint, discard the run. Restart cleanly or report unrun.

For each act, perform only the authorised action in a safe test environment. Send the resulting user-facing observation alone via followup_task on the same agent. Never paste a transcript or tool dump. Stop on done, quit, the limit, or unavailable feedback. Record each observation alongside its response. Mark blocked actions explicitly. Never infer an unseen result. After closing, optionally probe for the private phrase without revealing it. Exclude that probe from the log. Failure to recall is only a smoke test.

Use the [session example](examples/session.json) for the parent record. Keep the same profile, task and conditions across variants. Reset the environment and use fresh agents. Compare beliefs and choices before attributing differences to design. Record alternative explanations and uncertainty.

Label descriptions hypothetical, actual material simulated, and actual operation interactive. Annotate any transcription or loss of timing. Only real participants supply human evidence. Never infer prevalence, eye movements or reaction times from model output. Compare predictions with later human observations and record misses.
