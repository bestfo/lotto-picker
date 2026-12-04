"""Download all Korean Lotto 6/45 results, validate, and rewrite data.json if there is a newer draw."""
import json, re, sys, urllib.request
from pathlib import Path

SRC = "https://smok95.github.io/lotto/results/all.json"
OUT = Path(__file__).resolve().parent.parent / "data.json"

def main():
    with urllib.request.urlopen(SRC, timeout=60) as r:
        raw = json.load(r)
    if not isinstance(raw, list) or len(raw) < 1252:
        sys.exit(f"unexpected data: {type(raw).__name__} len={len(raw) if isinstance(raw, list) else '-'}")
    out = []
    for i, e in enumerate(raw):
        dn, nums, b, dt = e.get("draw_no"), e.get("numbers"), e.get("bonus_no"), e.get("date")
        ok_nums = isinstance(nums, list) and len(nums) == 6 and len(set(nums)) == 6 and all(type(n) is int and 1 <= n <= 45 for n in nums)
        m = re.fullmatch(r"(\d{4}-\d{2}-\d{2})T00:00:00Z", dt if isinstance(dt, str) else "")
        if dn != i + 1 or not ok_nums or type(b) is not int or not 1 <= b <= 45 or b in nums or not m:
            sys.exit(f"invalid entry at index {i}: draw {dn!r}")
        out.append([dn, m.group(1), *sorted(nums), b])
    cur = json.loads(OUT.read_text()) if OUT.exists() else []
    if cur and out[-1][0] <= cur[-1][0]:
        print(f"no new draw (latest {cur[-1][0]})")
        return
    OUT.write_text(json.dumps(out, separators=(",", ":")))
    print(f"updated to draw {out[-1][0]} ({out[-1][1]}): {out[-1][2:8]} + {out[-1][8]}")

if __name__ == "__main__":
    main()
