# Authored Change
**When:** An agent will change something a person authors in a tool, such as an Animator, a Behavior Graph, a Shader Graph, a prefab or a CMS schema.
**Steps:**
1. `in-my-words`: the change, and who owns the asset.
2. `touch-plan`: how each asset will be changed, and the flags. In a game project, use `asset-touch` from `ash-stack-games`.
3. `impact-mapper`: what the planned change affects, from the touch points.
4. Make the change with the method the person approved.
5. Show the result in the asset's own tool: a screenshot, or a `clip-proof` clip when timing matters.
6. The asset's owner confirms the result.
**Stop:** The owner confirms, or the person stops the work.
**Guardrails:** Use only approved methods. A new method during the work needs a new approval. Never make a side door that overrides the asset.
