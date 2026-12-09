---
name: explain-a-number
description: Explain why a product number went up or down. Use when someone asks why a metric moved, dropped, spiked or changed.
---

# Explain a number

Order credit: Frank Lee (Amplitude) on The Growth Podcast.

## Steps
1. Check the definition in `context/words.md`. Use it exactly.
2. Get the number for the last 4 periods, total **and split by** the 2–3 groups most
   likely to differ (plan, country, device, signup source…). Write a small script
   for the counting. Never count in your head.
3. Find where the change is concentrated. An average can hide a problem in one group.
4. Check release notes and `context/decisions.md` for anything that shipped just before.

## Output (save to `outputs/explain-<metric>.md`), in this order
1. **What happened** — before and after, with dates
2. **Where** — which group
3. **Best guess why** — labelled as a guess
4. **Proof** — the numbers and the release or event that support it
5. **What it means** — in money or customers, one line
6. **Next step** — the cheapest check that would confirm or kill the guess

## Stop and ask me
- Before recommending a rollback, a price change or a message to customers
