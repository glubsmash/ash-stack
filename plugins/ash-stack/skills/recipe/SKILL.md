---
name: recipe
description: Run a named recipe, an ordered set of ash-stack skills for a known workflow, or find the right recipe. Use when the user names a recipe, or the task matches a workflow in the recipe-book; skip for work one skill handles.
---

# Recipe

A recipe is a short file that lists skills in order for one workflow. Recipes live in the recipe-book: `../../recipe-book/` in this plugin, and `recipe-book/` in the `ash-stack-games` plugin if it is installed. Use [Create Recipe](../create-recipe/SKILL.md) to write a new one.

1. **Find the recipe.** If the user names one, open it. If not, list the recipe-book, match the task to the "When" line, and name the best match in one line. If none fits, say so and use the [router](../ash-stack/SKILL.md).
2. **Show the plan.** List the steps in order. Mark any step you will skip as `skip: <reason>`. Do not drop a step without saying so.
3. **Run the steps in order.** For each step, read that skill and follow it within the user's scope. Use only what the step says it returns. Keep a one-line result for each step.
4. **Respect the stop line.** Stop when the recipe's "Stop" condition is true, or when the user stops you. Do not add steps the recipe does not list.
5. **Carry guardrails.** Restate every active "do not touch" instruction from the [intent log](../intent-log/SKILL.md) before any step that changes something.

Return the final result the recipe asks for. Add the list of steps run, skipped (with reason), and the open questions. Keep it short. Write in the [style note](../../STYLE.md) style.
