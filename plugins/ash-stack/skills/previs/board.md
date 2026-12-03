# Previs Board

Keep the pack in `previs/<issue number>/`, or `previs/<short name>/` before an issue exists: `board.html`, the images, and `prompts.md` for pending slots. Commit the folder only when the owner wants it kept. Publish the board as a page when this agent can. When an issue exists, attach the key images to it and link the board from the spec's Visuals section.

## Layout

One HTML page, in this order:

1. **Header.** The issue link, the depth, the date, and the agent that made it.
2. **Visual brief.** Each question or assumption, numbered `Q1`, `Q2` and so on.
3. **Style key.** The palette, how things are drawn, and notes on each character. Include it when the Look layer ran or any visual will be generated.
4. **One section for each layer that ran.** For each visual, show:
   - its heading, from the [fallbacks](fallbacks.md#rules) rules
   - the visual, or a pending slot
   - the method used: best, next or last
   - the review mark and the owner's note
   - **Raised:** each question the visual exposed that the spec does not answer
5. **Pending.** Each pending slot, with its ready prompt and the tool it needs.
6. **Raised.** Every raised question, with its visual. Spec Builder takes each one as a gap or a decision sub-issue.
7. **Decisions.** Each `yes` visual, with the spec decision it supports.

Check that the board renders, with a screenshot when the agent can. Fix overlaps and missing parts before review.

## Pending slots

A pending slot shows the fallback visual and the ready prompt. Another agent that has the tool can run Previs to fill pending slots. It replaces the slot, records the method, and resets the mark to unreviewed.

## Review marks

| Mark | Meaning | Next |
|---|---|---|
| `yes` | The visual shows what is wanted. | Add a spec decision. |
| `change` | Close, with changes in the note. | Make another pass. |
| `no` | Wrong direction. | Remove it, or ask for options. |
| unreviewed | The owner has not marked it. | Flag it in the spec. Do not block. |
