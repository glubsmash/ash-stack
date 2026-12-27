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

Review stdout before sending it verbatim. The script limits fields and checks literal phrases. It cannot detect paraphrases or enforce a launch setting. Confirm no inherited history or relevant ambient project instructions. A fresh conversation can still share tools, memory and files. Disable access where supported. Never give the participant access tasks, or file paths other than a staged image or page. If the runtime exposes study details, the participant uses a tool for anything but that image or page, or the facilitator gives a hint, discard the run. Restart cleanly or report unrun.

## Choose the view

Ask whether participants get images, text or both. Default to images when the material is visual and the participant can see them. Text suits readers, quick checks and models without vision. Describe only what is visible, and drop no detail that could mislead.

Look at each image first. Remove annotations, study labels and private data; the script cannot read them. Stage it with the script, which copies it under a neutral name in its own folder:

```sh
python3 scripts/persona.py brief profile.json start.json private.json --image opening.png
python3 scripts/persona.py show next.png
```

For images only, set `observation` in the start file to "See the image." For both, send the text description with every image.

Send the output of `show` as the next observation. Attach the image directly when the runtime allows it. For images only, check that `noticed` in the first reply names something from the image. If the participant cannot open it, report unrun or restart in text. Do not switch views mid-session. Start `conditions` in the log with `view: image`, `view: text` or `view: both`, so that `compare` rejects unlike views. Log each image by its original name.

## Operate and record

When there is a working page, let the participant operate it. Stage a self-contained page with `python3 scripts/persona.py show page.html`, which copies it under a neutral name. Check that nothing visible, including the page title, names the study. Try the exact version that each participant will get. Remove prompts and controls that give help the real person would not have. If you keep one, say what it gives away. Confirm that the participant has a browser it can use and a model that can judge pictures. Use the lowest reasoning effort that can do the job. Try one participant before you start the rest. If it cannot operate, cannot see pictures or replies BLOCKED, stop and tell the owner what is missing and what the result could not show. Continue as operator only when the owner accepts that. Add `view: page`, and `operator: participant` or `operator: parent`, to `conditions`.

In every session, record each action and what the participant experienced. Stop on done, quit, the limit or a block. If the participant cannot start, report the session as unrun. The staged page is a copy, so save what the participant made before you close it.

When a participant operated a page, read its own session log afterwards. Confirm that it opened pictures after its actions, watched the final result and did not read the page's text or code. If you cannot confirm this, say so first in the report, and do not say that it saw anything.

When the parent operates, for each act, perform only the authorised action in a safe test environment. Send the resulting user-facing observation alone via followup_task on the same agent. Never paste a transcript or tool dump. Stop when feedback is unavailable. Mark blocked actions explicitly.

Never infer an unseen result. After closing, optionally probe for the private phrase without revealing it. Exclude that probe from the log. Failure to recall is only a smoke test.

Use the [session example](examples/session.json) for the parent record. Keep the same profile, task and conditions across variants. Reset the environment and use fresh agents. Compare beliefs and choices before attributing differences to design. Record alternative explanations and uncertainty.

Label descriptions hypothetical, actual material simulated, and actual operation interactive. Annotate any transcription or loss of timing. Only real participants supply human evidence. Never infer prevalence, eye movements or reaction times from model output. Compare predictions with later human observations and record misses.
