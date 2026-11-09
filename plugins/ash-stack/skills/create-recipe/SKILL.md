---
name: create-recipe
description: Write a new recipe, an ordered set of ash-stack skills for one workflow, and save it in the recipe-book. Use when the user describes a workflow they repeat, or asks to turn a conversation into a recipe; skip when they want to run a recipe (use Recipe).
---

# Create Recipe

Use this to write a recipe that [Recipe](../recipe/SKILL.md) can run. Keep it small. A recipe is a path through skills, not a new skill.

1. **Get the workflow.** Use the user's description, or the conversation they point to. Read only what they point to, and only their own messages.
2. **Name the trigger.** Write one "When" line in the situation's words. Give the recipe a short kebab-case name.
3. **Choose the skills.** Use the [router](../ash-stack/SKILL.md) table. Pick the fewest skills that cover the workflow. Each step must add something no other step adds. Put game skills in the games recipe-book.
4. **Write each step.** One line: the skill, and what it must return.
5. **Set the stop line.** State when the recipe is done. Add guardrails that must hold in every run, if the workflow has any.
6. **Test it on a real case.** Walk one real past case through the steps. Remove any step that changed nothing. Add any step that was missing.
7. **Save it.** Write `<name>.md` in `recipe-book/` of the plugin whose skills it uses. Keep the file under about 120 words.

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
