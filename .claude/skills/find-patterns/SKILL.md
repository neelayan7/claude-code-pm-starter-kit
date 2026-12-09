---
name: find-patterns
description: Find the top themes across sales calls, support tickets, interviews or feedback, with counts and exact quotes. Use when someone asks what customers keep saying, why deals are lost, or what the top complaints are.
---

# Find patterns

## Steps
1. Read every file in the folder I point to. Don't skim, don't sample.
2. Write one row per theme per file into `outputs/tags.csv` with columns
   `file,theme,quote`. The quote is copied exactly. Keep themes to 5–8 names.
3. Count with a script: how many **files** each theme appears in (once per file).
4. Before reporting, check every quote appears word for word in its file.

## Output (save to `outputs/patterns.md`)
- Top 3 themes: how many files each came up in, plus one exact quote each
- One sentence per theme: what we could change
- Anything surprising that doesn't fit

## Rules
- Never paraphrase inside quote marks.
- If there are fewer than 8 files, say the counts are too small to rank.
