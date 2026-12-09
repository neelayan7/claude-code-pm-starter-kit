"""A rule Claude can't skip: block any edit to data/raw/.

Claude Code runs this before every Edit or Write (see .claude/settings.json).
It reads the tool call as JSON on stdin. Exit code 2 blocks the action and the
message on stderr is shown to Claude, so it knows why.
"""
import json
import sys

call = json.load(sys.stdin)
path = (call.get("tool_input") or {}).get("file_path", "")
norm = path.replace("\\", "/").lower()

if "/data/raw/" in norm or norm.startswith("data/raw/"):
    print("Blocked: data/raw/ is the source of truth and is read-only. "
          "Write results to outputs/ instead.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
