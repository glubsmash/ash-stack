# Cards

A card is one thing the participant meets: a screen, a message, a page, a sound, a place, or something another person says or does.

## What a card must have

1. **What is there.** Everything the participant can see or hear, with the real words.
2. **What they can do.** Each action the participant can take.
3. **What happens next.** The card that each action leads to.
4. **Operator notes.** Anything the operator must remember, such as "the visit is now booked". Participants never see these.

Never put a hint, a label for the reader or the test question on the card itself.

## Medium

Use whatever this agent can make that brings the participant closest to the idea. Mix them freely.

- **Generated images** for a place, a person, an object or a screen. Check that the words in the image are right.
- **Audio** for speech, music or alerts. Give a caption too.
- **HTML and SVG** for screens with choices.
- **Chat** when a quick description is enough.

Keep one level of roughness across the cards. Never claim media that no tool made.

## Template

Copy [template.html](template.html) to `previs/<short name>/paper.html` and replace the example cards. The page is plain HTML, so it needs no server. It works as follows:

- Each `<section class="card" id="card-N">` is a card. The first one opens first.
- `data-go="card-2"` on a button leads to that card. A button without it is logged as a gap.
- To use a picture as a card, put an `<img>` in the card and lay buttons under it.
- The **Operator** view shows every card, its notes, each action and the session log. The sheet is built from the cards, so it stays correct.
- Printing gives one card per page, without notes.
- `paper.html?only#card-2` shows one card with nothing around it. Take persona screenshots from that address.

Click through every action once before you hand it over. In the Operator view, fix each action marked "no card", or keep it as a known gap.
