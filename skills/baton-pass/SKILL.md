---
name: baton-pass
description: Transfer ongoing work to a new chat when the user requests a handoff or continuing context is unreliable; preserve accepted decisions, live state and authorization.
---

# Baton Pass

A requested baton pass means a new chat with a new lead. A receiver resumes the task; receiving this skill does not request another transfer.

At roughly 60 active minutes or four known compactions, assess continuity. Keep a healthy lead; transfer for a user request, context capacity or concrete continuity failure. Ordinary pauses need no transfer. Estimate time and compactions only from available signals.

1. **Checkpoint once.** Reuse the current continuation record. Carry the observable outcome, behavior to preserve, settled decisions, open questions, implemented/verified scope, evidence links, first unresolved boundary and cheapest useful next action. Include checkout/branch, relevant dirty work, ownership, authorization and stop conditions. Preserve required checks and failed attempts across chats; exclude superseded chronology from the current brief.
2. **Resolve settings.** Carry explicit user-selected lead and worker settings; otherwise use configured defaults. Consult `config.toml` for worker defaults when needed. Omit model/effort arguments when the chat tool uses configured defaults; pass resolved settings explicitly when the worker tool requires it. Report unsupported settings. A handoff does not independently authorize delegation.
3. **Account for live state.** Use existing read-only tools to identify the actual project/Editor, Play/pause state, modal blockers and active operation when relevant; unavailable observations remain unknown. Preserve paused incidents and healthy running work. Restore task-owned temporary scene, input and runtime changes when safe before returning control; otherwise carry the exact restoration obligation, owner and next action. A backup is not a restored Editor.
4. **Create the new chat.** Within existing authorization, use the app's new-chat tool (`create_thread` when available), with its required project lookup, checkpoint and continuation request. A worker or document alone is not a transfer. If creation is unauthorized or unavailable, preserve a continuation prompt and report the handoff incomplete.
5. **Confirm startup.** Retain the returned chat ID and use one short, bounded status wait to confirm the receiver started. Report queued setup as pending and unavailable status as unconfirmed; creation alone does not establish startup. Include the chat link or ID. After dispatch, the outgoing lead observes status only. Inspect the same chat after a timeout before considering a retry; avoid duplicate creation.
6. **Resume from changed facts.** The receiver reconciles branch/HEAD, relevant dirty files, active operations and restoration obligations before mutation. Reuse settled decisions and valid evidence. Confirm unresolved consequential behavior choices before encoding them in a fix or test. Another costly check needs a changed premise or remaining claim it can resolve. Close when required outcomes, checks and restoration obligations are accounted for; optional cleanup does not extend the task.
