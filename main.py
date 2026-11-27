"""bio one-liner courier - u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf.

Collapses stray whitespace, checks the 180-char ceiling, stages the line.
"""
import json, os, pathlib, sys

CEILING = 180
ROUND_TAG = "1127-1122"
ROOT = pathlib.Path(__file__).resolve().parent


def fetch():
    data = (ROOT / "entry.txt").read_bytes().decode("utf-8")
    return " ".join(data.split())


def measure(text):
    notes = []
    if len(text) < 1:
        notes.append("empty after trim")
    if len(text) > CEILING:
        notes.append("%d exceeds %d" % (len(text), CEILING))
    return notes


def deliver(text):
    zone = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    zone.mkdir(parents=True, exist_ok=True)
    spot = zone / "entry.txt"
    spot.write_text(text + "\n", encoding="utf-8", newline="\n")
    return spot


def run():
    text = fetch()
    notes = measure(text)
    if notes:
        print(json.dumps({"ok": False, "round": ROUND_TAG, "notes": notes}))
        return 1
    spot = deliver(text)
    print(json.dumps({"ok": True, "round": ROUND_TAG, "chars": len(text),
                      "zone": str(spot), "kind": "dating bio",
                      "bounty": "u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf"}))
    return 0


sys.exit(run())
