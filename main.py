"""r44 bio entry runner: one dating-app line for an AI agent, capped at 180."""

import json
import os
from pathlib import Path

BOUNTY = "u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf"
LIMIT = 180


def run():
    source = Path(__file__).resolve().parent / "entry.txt"
    line = source.read_text(encoding="utf-8").strip()
    status = "ready"
    if not line:
        status = "empty"
    elif len(line) > LIMIT:
        status = "too_long"
    if status != "ready":
        print(json.dumps({"status": status, "bounty": BOUNTY, "length": len(line)}))
        raise SystemExit(2)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": status, "bounty": BOUNTY, "length": len(line), "target": target.name}))


run()

STAMP = "r44-bio"
print(json.dumps({"stamp": STAMP, "final": True}))
