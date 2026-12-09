# Claude Code starter kit for Product Managers

From Neel Sikdar's YouTube video *How I Use Claude Code as a Product Manager*.
Copy this folder, fill in the four files in `context/`, and open it in Claude Code
(desktop app → Code tab → open folder, or `claude` in a terminal).

See it working on a made-up company: [acme-crm-sandbox](https://github.com/neelayan7/acme-crm-sandbox)
(a low-risk change that went in automatically, and a high-risk one waiting for an engineer).

## What's inside
| Path | What it is |
|---|---|
| `CLAUDE.md` | The short note Claude reads every time. Keep it under ~40 lines. |
| `context/product.md` | What you sell, who buys it, how it works |
| `context/words.md` | What your words mean ("active user = …"). The most underrated file. |
| `context/decisions.md` | What you already decided, and why |
| `context/lessons.md` | Every time Claude gets something wrong, add one line here |
| `.claude/skills/explain-a-number/` | Recipe: why did a number go up or down? |
| `.claude/skills/find-patterns/` | Recipe: top themes in calls, tickets or feedback, with exact quotes |
| `.claude/skills/plan-with-decisions/` | Recipe: idea → plan + the decisions only you should make → stop |
| `.claude/hooks/protect_raw_data.py` | A rule Claude can't skip: it can never edit `data/raw/` |

## Your first week
1. **Day 1:** fill in `context/`. Don't write more than a page per file.
2. **Day 2:** put one real export in `data/raw/` (cancellations, tickets, survey). Ask a real question.
3. **Day 3:** every time you correct Claude, add a line to `context/lessons.md`.
4. **Day 5:** the task you did twice this week becomes a recipe. Copy a skill folder and edit it.

## Not a Product Manager yet? Use it as a portfolio project
1. Fill in `context/` for an app you use every day (Zomato, Swiggy, Spotify, the product at your job).
2. Put public data in `data/raw/`: 200 Play Store or App Store reviews, or a public dataset.
3. Use `find-patterns` to get the top 3 complaints with exact quotes and counts.
4. Use `plan-with-decisions` to plan one fix, and list the decisions you'd make.
5. Push it to GitHub and link it on your resume.

## Small things that matter
- Short `CLAUDE.md`. Delete any line that wouldn't cause a mistake if it were gone.
- Anything that must *always* happen goes in a hook, not in `CLAUDE.md`.
- Turn off connections you're not using. Each one fills Claude's working memory.
- Start a fresh chat (`/clear`) between unrelated tasks.
- Ask for numbers from a script, never from Claude's head.
- Read any recipe before you install it. Recipes can hide instructions.

## Credits
`plan-with-decisions` is adapted from Aakash Gupta's
[Ship to Production Kit](https://github.com/aakashg/ship-to-production-kit) (MIT).
The testing approach in the video comes from
[eval-design](https://github.com/YoursSarcastically/eval-design) (MIT).
Context layers follow Teresa Torres; the "explain a number" order follows Frank Lee (Amplitude).
