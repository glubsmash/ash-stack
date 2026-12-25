# Previs Fallbacks

Use the first method that this agent can make. The board records the method for each visual.

| Visual | Layer | Best | Next | Last |
|---|---|---|---|---|
| Concept image | Look | A generated image, with the [Picture It](../picture-it/SKILL.md) prompt steps | An SVG sketch, or reference images the owner supplies | A ready prompt |
| Storyboard or comic | Journey | Generated panels | SVG or HTML panels with simple shapes and captions | A panel script: scene, action, caption |
| Analogy | Journey | [Illustrate](../illustrate/SKILL.md), drawn | Illustrate, as text | |
| Beats | Journey | [Beat Planner](../beat-planner/SKILL.md) as a timeline diagram | Beat Planner as a list | |
| Diagram, state flow or flow chart | Structure | Mermaid | | |
| Impact map | Structure | [Impact Mapper](../impact-mapper/SKILL.md) as Mermaid | A table | |
| Touch map | Structure | The [Touch Plan](../touch-plan/SKILL.md) table. Add Mermaid only when connections branch or overlap. | | |
| Wireframe or mockup | Tools and UI | A rough HTML page on the board | A text wireframe on the board | |
| Interactive prototype | Tools and UI | [Paper Prototype](../paper-prototype/SKILL.md), linked from the board | A wireframe for each state | |
| Clip | Any | [Clip Proof](../clip-proof/SKILL.md) | Still frames | A step list |

## Rules

- Prefer Mermaid when it can show the point. It is editable and needs no upload. On the board, draw it as SVG and keep the Mermaid source beside it for the issue, because the board may not load scripts from the web.
- Take a screenshot of an HTML visual only to attach it to the issue.
- Label each generated image "illustrative, not final art".
- Make a style key before any generated image or panel. Ask the owner for art references, such as a palette or a character sheet.
- Make one visual for each role when roles see the same thing differently, such as an inspector for an artist and for a level designer.
- Give each visual a heading with its type, the roles and the question it answers: `### Wireframe: Inspector (Artist): Q3`.
