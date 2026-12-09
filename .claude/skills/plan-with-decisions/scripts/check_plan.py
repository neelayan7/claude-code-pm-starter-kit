"""Check a feature plan before anyone builds it. Exit 0 = OK, 1 = problems.

Usage: python check_plan.py plans/<feature> [--build]
  --build  also require the human APPROVED line and every `needs you` row answered.
"""
import os
import re
import sys

folder = sys.argv[1]
build = "--build" in sys.argv
problems = []

plan_path = os.path.join(folder, "PLAN.md")
dec_path = os.path.join(folder, "DECISIONS.md")
for p in (plan_path, dec_path):
    if not os.path.exists(p):
        problems.append(f"missing {p}")
if problems:
    print("\n".join(problems))
    sys.exit(1)

plan = open(plan_path, encoding="utf-8").read()
first = plan.splitlines()[0].strip() if plan.strip() else ""
examples = len(re.findall(r"^\s*[-*\d.]+\s*When\b", plan, re.M | re.I))
if examples < 8:
    problems.append(f"PLAN.md has {examples} 'When ___, then ___' examples; need at least 8")

rows = [l for l in open(dec_path, encoding="utf-8") if l.startswith("|") and re.match(r"\|\s*\d+", l)]
needs = [r for r in rows if "needs you" in r.lower()]
unanswered = [r for r in needs if r.rstrip().rstrip("|").split("|")[-1].strip() == ""]
if not 8 <= len(rows) <= 15:
    problems.append(f"DECISIONS.md has {len(rows)} rows; need 8-15")

print(f"Examples: {examples} | Decisions: {len(rows)} | Need you: {len(needs)} | Unanswered: {len(unanswered)}")
if build:
    if not re.match(r"Status: APPROVED by \S+", first):
        problems.append("Not approved: line 1 of PLAN.md must be 'Status: APPROVED by <name> <date>' (a human writes it)")
    if unanswered:
        problems.append(f"{len(unanswered)} 'needs you' decisions are unanswered")
elif not first.startswith("Status: DRAFT"):
    problems.append("Line 1 of PLAN.md must start with 'Status: DRAFT' until a human approves")

if problems:
    print("\n".join("PROBLEM: " + p for p in problems))
    sys.exit(1)
print("OK - ready for a human to review." if not build else "OK - approved, build milestone 1 only.")
