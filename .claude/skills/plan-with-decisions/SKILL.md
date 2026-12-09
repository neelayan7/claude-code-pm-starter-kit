---
name: plan-with-decisions
description: Turn a feature idea or customer request into a plan, plus a list of decisions only a human should make, then stop for approval. Use when someone asks to plan, scope or write a PRD for a feature, or describes a feature idea. Never writes product code.
---

# Plan with decisions

Adapted from Aakash Gupta's Ship to Production Kit (design-agent, MIT licence),
based on the system Shuhao Zhang (TinyFish) showed on The Growth Podcast.

## The one rule
No product code until a human writes this line at the top of `PLAN.md`:
`Status: APPROVED by <name> <date>`
"Looks good" in chat is not approval.

## Steps
1. Read `context/` first. Never ask a question the files already answer.
2. Restate the idea in 3 sentences: what, for whom, why now.
3. Push back once: the strongest reason **not** to build it, and the
   "do nothing" option.
4. Write `plans/<feature>/PLAN.md` from `templates/PLAN.md`. Line 1 must be
   `Status: DRAFT - waiting for approval`.
5. Write `plans/<feature>/DECISIONS.md` from `templates/DECISIONS.md`: 8–15 rows.
   For each, decide who should make the call using the four questions below.
6. Run `python .claude/skills/plan-with-decisions/scripts/check_plan.py plans/<feature>`.
   Fix anything it flags.
7. **Stop.** Tell me how many decisions need me and list them. Do nothing else.

## Who decides? (mark the row `needs you` if any answer is yes)
1. Would a customer notice it, or could it lose us a customer?
2. Does it touch money, pricing, data privacy, or who can see what?
3. Is it hard to undo after it ships?
4. Does it go against something in `context/decisions.md`?

Otherwise mark it `Claude decides` and write the choice and the reason.

## After approval
Build only the first milestone in `PLAN.md`, on a new branch, then open a change
for review. Stop before the next milestone.
