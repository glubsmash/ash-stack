---
name: touch-plan
description: Before any edit, state how the agent will change each existing system or authored asset it touches, and flag risky methods. Use when a task changes an existing system, or an asset a person authors in a tool, such as an Animator or a graph; skip new, isolated code.
---

# Touch Plan

[Impact Mapper](../impact-mapper/SKILL.md) traces what a change affects. This skill says how the agent will make the change. Run it before Impact Mapper and before any edit.

1. **List the touch points.** Name each existing system, asset or file the change will touch.
2. **Fill a row for each one.**

| Touch point | Authored by | Method | Keeps or loses | How you see it | Check | Undo |
|---|---|---|---|---|---|---|

   - **Method** is one of: project tooling, the tool's own API, a raw file edit, added alongside, controlled from code, or handed to a person.
   - **Keeps or loses** names what the method keeps or breaks, such as layout, references, tuned values or a readable diff.
   - **How you see it** is the view where the owner checks it, such as a screenshot of the graph.
   - **Check** names the behavior that must hold in that view, compared before and after. First record what the view shows now. List what must stay the same, then what the spec adds, such as "keep: the 0.5 s pause right before the gauge; add: the white cue before the sparkle".
3. **Pick the method in this order.**
   - The project's own tooling for that asset. Look in AGENTS.md, the repo's editor scripts and its command-line tools.
   - The tool's own API or command line.
   - Any other method, only with the person's approval.

   When you find project tooling that AGENTS.md does not name, suggest a line for it. In a game project, read `asset-touch` in `ash-stack-games`.
4. **Flag these:**
   - **Side door:** code that overrides an authored system, so the asset no longer shows what happens.
   - **Foreign method:** a method the owner does not use, such as a raw edit of a graph file.
   - **Hidden result:** a change that cannot be seen in its own tool.
   - **Parallel system:** a new system next to one that does the same job.
5. **Stop.** Make no edit until the person approves the plan.

Put the table under Implementation Decisions when a spec exists. Otherwise show it in the chat. Return the table, the flags and the approvals. Write in the [style note](../../STYLE.md) style.
