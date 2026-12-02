# Spec Visuals

Offer a visual when it shows something text cannot: a flow, a layout, a sequence, or a look. Offer it once at the stage it supports. The person picks or skips it.

## Types

| Type | Use it for | How to make it |
|---|---|---|
| Diagram | Flow, state, sequence, data or structure | Mermaid in the issue. Keep labels short. |
| Wireframe or mockup | A screen, inspector, menu or HUD layout | A rough HTML page. Take a screenshot. The person attaches it to the issue. |
| Storyboard or comic | A sequence a player or user lives through | A script with one line per panel: the scene, the action, and the caption. Make one image per panel only if an image tool exists. |
| Concept image | A look, mood or style | Follow the prompt steps in [Picture It](../picture-it/SKILL.md). |
| Clip | Existing behavior to change or keep | Use [Clip Proof](../clip-proof/SKILL.md). The person attaches the clip to the issue before Clip Proof deletes the local copy. |

Prefer Mermaid when it can show the point. It is editable, its changes show as text diffs, and it needs no upload. Never claim an image exists when no tool made it. Give the prompt or script instead.

## Placement

Put a visual in the section it supports. Put a visual that covers the whole spec in the Visuals section. Give each visual a heading with its type, roles and story IDs:

```markdown
### Wireframe: Inspector (Artist): A2, A5
### Wireframe: Inspector (Level designer): L1
```

Make one visual for each role when roles see the same thing differently. List every visual in the Visuals section, in spec order, grouped by type.
