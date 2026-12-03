---
name: asset-touch
description: Give the safe way for an agent to change each Unity authoring tool, how to see the change, and what a raw edit breaks. Use with Touch Plan when a task touches an Animator, a graph, a Timeline, a prefab, a scene or a ScriptableObject.
---

# Asset Touch

Use this with Touch Plan (in `ash-stack`). First use the project's own editor tooling. Then use Unity's command-line and pipeline tools, such as the `unity-cli` skill when it is installed. This table is the fallback. Check each method against the project's Unity and package versions.

| Tool | Default method | How you see it | A raw edit breaks |
|---|---|---|---|
| Animator | An editor script that uses `AnimatorController`, with Undo | A screenshot of the Animator window | State and transition references, layout |
| Behavior Graph | The project's graph authoring tools, if it has them. Otherwise a custom node in C#, and a person wires it into the graph. | A screenshot of the graph, or the project's graph inspection output | Node links, the authoring and runtime graph pair. **Any edit:** stack order and horizontal position set execution order, so an insert can reorder behavior. A saved graph renumbers its IDs, so the diff hides the change. |
| Shader Graph | A Custom Function node with an HLSL file, or a Sub Graph. A person wires it in. | A screenshot of the graph and a material preview | Node IDs and slots; the format changes between versions |
| VFX Graph | An HLSL block or operator where the version has one. Otherwise hand it to a person. | A clip of the effect | Node links; the graph may not load |
| Timeline | An editor script that uses `TimelineAsset` tracks and clips | A screenshot of the Timeline window | Bindings to scene objects |
| Prefab | `PrefabUtility` with Undo | The prefab in Prefab Mode | File IDs, overrides on instances and variants |
| Scene | An editor script with `SerializedObject` and Undo, then save the scene | A screenshot of the Scene view | File IDs and object references |
| ScriptableObject | `SerializedObject` or the Inspector | The Inspector | Saved values when a field is renamed without `FormerlySerializedAs` |

Unity documents no graph-editing API for these tools, but some projects edit graphs with their own tooling. Unless the project or Unity's tools can edit the graph, add logic through code nodes, and hand the graph wiring to a person.

**Side doors.** Do not set Animator parameters, graph values or material values from code to get around the asset. If code must drive the asset, show the driver in the asset, such as a named parameter or a blackboard variable.
