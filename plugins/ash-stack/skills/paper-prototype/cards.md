# Cards

A card is one thing the participant meets: a screen, a message, a page, a sound, a place, or something another person says or does.

## What a card must have

1. **What is there.** Everything the participant can see or hear, with the real words.
2. **What they can do.** Show only the choices that people would see in real life. Keep the other likely actions in the operator notes, such as what a person might say at a counter.
3. **What happens next.** The card that each action leads to.
4. **Operator notes.** Anything the operator must remember, such as "the visit is now booked". Participants never see these.

Never put a hint, a label for the reader or the test question on the card itself. A button must not repeat the task's words. Leave out targets, scores and arrows that show the right answer, unless they belong to the idea.

## Keep three things apart

People must see at a glance which is which:

1. **The idea.** Everything that would exist in the finished thing.
2. **Stand-ins.** Controls that act for the world, such as "the customer arrives". Put them in one marked area outside the idea, and name what they stand in for. They offer the actions people really have, and never name the steps of the task.
3. **The prototype.** Instructions, restart and log. Keep them outside both.

If making and trying are hard to tell apart, give them separate views.

If people make things in the prototype, keep their work when they switch or reload, or warn them before anything discards it. When someone else must open the result, let people save it and open it again.

## Medium

Use whatever this agent can make that brings the participant closest to the idea. Mix them freely. Spend the effort on what the person must judge.

- **Generated images** for a place, a person, an object or a screen. Check that the words in the image are right.
- **Audio** for speech, music or alerts. Give a caption too.
- **HTML and SVG** for screens with choices.
- **Chat** when a quick description is enough.

Never claim media that no tool made.

## Template

When HTML suits the idea, copy [template.html](template.html) to `previs/<short name>/paper-1.html` and replace the example cards. Number each new version and keep the old ones. The page is plain HTML, so it needs no server. It works as follows:

- Each `<section class="card" id="card-N">` is a card. The first one opens first.
- `data-go="card-2"` on a button leads to that card. A button without it is logged as a gap.
- Put a button inside `<div class="notes">` for an action that the participant must think of. Only the operator sees it.
- To use a picture as a card, put an `<img>` in the card. Add buttons under it only for choices that would be visible.
- **I want to do something else** takes any free answer and logs it. The operator then picks the matching card, or logs a gap.
- `paper-1.html?operator` adds a view of every card, its notes and each action. Do not give that address to a participant. The sheet is built from the cards, so it stays correct.
- Printing gives one card per page, without notes.
- `paper-1.html?only#card-2` shows one card with nothing around it. Take persona screenshots from that address.

If people open a file, give them one self-contained file. Copy it alone into an empty folder and try it there. Check that the content appears and the first action works. Click through every action once before you hand it over. In the operator view, fix each action marked "no card", or keep it as a known gap. When someone uses the page alone, ask them to copy the session log back to you.
