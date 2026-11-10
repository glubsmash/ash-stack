# Teach Back Map

## Scale

0 unaware · 1 heard of it · 2 can follow along · 3 can do with help · 4 can do alone · 5 can teach it

The default target is 4. Use 5 if the user asks for full mastery. Level 5 needs an edge case or an adversarial question handled, and an explanation clear enough to trust the user to teach it.

## Map format

Use U+2588 (█) and U+2591 (░) for the bars, two cells for each level. Overall is the sum of levels divided by 5 × the number of subskills.

```
Topic: <topic>                  target: 4/5   overall: ██████░░░░ 58%
--------------------------------------------------------------------
<subskill A>        [████████░░] 4/5  last review <date>
<subskill B>        [██████░░░░] 3/5  <- current focus
<subskill C>        [██░░░░░░░░] 1/5
--------------------------------------------------------------------
Misconceptions: <each one, and whether it is fixed>
Covered: <what was taught>
```

## User commands

- **"show progress"**: show the map.
- **"harder"** or **"easier"**: change the difficulty.
- **"just tell me"**: answer the current question directly, then go back to questions.
- **"pause"**: save the map and stop.
- **"resume <topic>"**: read the map file and continue.
