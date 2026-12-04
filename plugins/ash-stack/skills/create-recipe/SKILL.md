---
name: create-recipe
description: Write a new recipe, an ordered set of ash-stack skills for one workflow, and save it in the recipe-book. Use when the user describes a workflow they repeat, or asks to turn a conversation into a recipe; skip when they want to run a recipe (use Recipe Book).
---

# Create Recipe

Use this to write a recipe that [Recipe Book](../recipe-book/SKILL.md) can run. Keep it small. A recipe is a path through skills, not a new skill.

1. **Get the workflow.** Use the user's description, or the conversation they point to. Read only what they point to, and only their own messages.
2. **Name the trigger.** Write one "When" line in the situation's words. Give the recipe a short kebab-case name.
3. **Choose the skills.** Use the [router](../ash-stack/SKILL.md) table. Pick the fewest skills that cover the workflow. Each step must add something no other step adds.
4. **Write each step.** One line: the skill, and what it must return.
5. **Set the stop line.** State when the recipe is done. Add guardrails that must hold in every run, if the workflow has any.
6. **Test it on a real case.** Walk one real past case through the steps. Remove any step that changed nothing. Add any step that was missing.
7. **Save it.** Save only in the ash-stack source repository. If this Recipe Book is an installed or copied version, do not write in it: updates replace it. Give the user the file and the index line as a proposed change to ash-stack. Write `<name>.md` in `recipes/` inside the [Recipe Book](../recipe-book/SKILL.md) skill. Add one line to its Recipes list: the name, the situation in the user's words, the file path. For a game recipe, add "Needs `ash-stack-games`". Keep the file under about 120 words.

Use this file format:

```
# <Name>
**When:** <situation>
**Steps:**
1. `<skill>`: <what it returns>
**Stop:** <done condition>
**Guardrails:** <optional>
```

Return the saved recipe and the case you tested it on. Write in the [style note](../../STYLE.md) style.
