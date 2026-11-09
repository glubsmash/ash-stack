# Environments

Open this file when the step in `SKILL.md` points here.

## Codex worker settings (step 2)

Consult `config.toml` for worker defaults when needed. Omit model/effort arguments when the chat tool uses configured defaults; pass resolved settings explicitly when the worker tool requires it. Report unsupported settings.

## Unity Editor live state (step 3)

Identify the actual project/Editor, Play/pause state, modal blockers and active operation. Restore task-owned temporary scene, input and runtime changes when safe before returning control. A backup is not a restored Editor.
