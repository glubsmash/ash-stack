# Previs Fallbacks

Use the first method that this agent can make. The board records the method for each visual.

| Visual | Layer | Best | Next | Last |
|---|---|---|---|---|
| Concept image | Look | A generated image, with the [Picture It](../picture-it/SKILL.md) prompt steps | An SVG sketch, or reference images the owner supplies | A ready prompt |
| Storyboard or comic | Journey | Generated panels | SVG or HTML panels with simple shapes and captions | A panel script: scene, action, caption |
| Analogy | Journey | [Illustrate](../illustrate/SKILL.md), drawn | Illustrate, as text | |
| Beats | Journey | [Beat Planner](../beat-planner/SKILL.md) as a timeline diagram | Beat Planner as a list | |
| Diagram, state flow or flow chart | Structure | Mermaid | | |
| Impact or touch map | Structure | [Impact Mapper](../impact-mapper/SKILL.md) or [Touch Plan](../touch-plan/SKILL.md) as Mermaid | A table | |
| Wireframe or mockup | Tools and UI | A rough HTML page and a screenshot | The HTML page alone | A text wireframe |
| Interactive prototype | Tools and UI | The `prototype` skill, when it is installed | A clickable HTML page | A wireframe for each state |
| Clip | Any | [Clip Proof](../clip-proof/SKILL.md) | Still frames | A step list |

## Rules

- Prefer Mermaid when it can show the point. It is editable and needs no upload.
- Label each generated image "illustrative, not final art".
- Follow the style key for every image and panel after the Look layer.
- Make one visual for each role when roles see the same thing differently, such as an inspector for an artist and for a level designer.
- Give each visual a heading with its type, the roles and the question it answers: `### Wireframe: Inspector (Artist): Q3`.
