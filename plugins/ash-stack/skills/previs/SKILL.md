---
name: previs
description: Picture a feature before the spec and the build, with a pack of visuals the owner reviews on one board. Use after the problem and outcome are settled, when the work has a look, a journey, connected states or a tool; skip when no layer applies, or when someone needs to use the idea rather than look at it (use Paper Prototype).
---

# Previs

Previs runs after Destination in [Spec Builder](../spec-builder/SKILL.md) and before Stories. Every visual answers one question.

1. **Propose a depth.** Open a layer only when its signal is present:

   | Layer | Signal |
   |---|---|
   | Look | new art, feel or mood |
   | Journey | a sequence a player or user goes through |
   | Structure | states, branches or several connected systems |
   | Tools and UI | a new or changed screen, inspector or authoring tool |

   Propose `skip`, `light` (one layer, one to three visuals) or `full`, with one line of reason. The owner confirms. On skip, write `skip: <reason>` in the spec's Visuals section and stop.
2. **Check abilities.** List what this agent can make from its tools. Never claim a visual that no tool made.
3. **Write the visual brief.** Draft the open questions and assumptions from the grilling. The owner confirms the list.
4. **Make the visuals.** Work in layer order. Start rough. Write a style key before any generated image. Use the first method in [fallbacks](fallbacks.md) that this agent can make. When a visual could go several ways, ask the owner whether to see options. Use [Thumbnails](../thumbnails/SKILL.md) when the options change how someone uses it. Make variations of the look here.
5. **Build the board.** Follow the [board](board.md) layout. Keep a pending slot with a ready prompt for each visual that needs a missing tool.
6. **Review.** The owner marks each visual `yes`, `change` or `no`. Each `yes` becomes a spec decision. Each `change` gets another pass.

To add a layer later, use the same board and style key. Pending and unreviewed visuals are flagged, not blocking. Return the board path, the marks, the raised questions, the pending slots and the decisions. Write in the [style note](../../STYLE.md) style.
