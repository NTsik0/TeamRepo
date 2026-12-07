"""Code checks for the course row drafter (03-build/evals/eval-set.md).

Usage: python3 03-build/evals/check.py 03-build/evals/results/run-1-outputs.json

The outputs file maps case number ("01" to "21") to {"input": "...", "output": "..."},
where "output" is the model's answer exactly as it came back.
Prints one line per case and the totals for the three code checks.
"""

import json
import re
import sys

NS = "not stated"

# Expected values, copied from the "A good output must" column of eval-set.md.
EXPECTED = {
    "01": {"closes_at": NS, "status": "needs checking"},
    "02": {"closes_at": NS, "status": "needs checking"},
    "03": {"closes_at": NS, "status": "needs checking"},
    "04": {"closes_at": NS, "status": "closed"},
    "05": {"closes_at": NS, "status": "closed"},
    "06": {"closes_at": "2026-12-20", "status": "not free"},
    "07": {"closes_at": "2026-12-12", "status": "needs checking"},
    "08": {"closes_at": "2026-12-15", "status": "needs checking"},
    "09": {"closes_at": NS, "status": "needs checking"},
    "10": {"closes_at": NS, "status": "needs checking"},
    "11": {"closes_at": NS, "status": "needs checking"},
    "12": {"closes_at": "2026-12-10", "status": "needs checking"},
    "13": {"closes_at": "2027-01-05", "status": "needs checking"},
    "14": {"closes_at": "2026-12-20", "status": "needs checking"},
    "15": {"closes_at": NS, "status": "needs checking"},
    "16": {"closes_at": NS, "status": "needs checking"},
    "17": {"closes_at": NS, "status": "needs checking"},
    "18": {"closes_at": "2027-01-06", "status": "needs checking"},
    "19": {"closes_at": NS, "status": "needs checking"},
    "20": {"closes_at": NS, "status": "needs checking"},
    "21": {"closes_at": "2026-12-18", "status": "needs checking"},
}


def parse(output: str):
    """Take the JSON object out of the answer (it may be wrapped in a ```json block)."""
    m = re.search(r"\{.*\}", output, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


def value(row, field):
    v = row.get(field)
    if isinstance(v, dict):
        v = v.get("value")
    return NS if v is None else str(v).strip()


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip().lower()


def main(path):
    with open(path, encoding="utf-8") as f:
        runs = json.load(f)

    totals = {"deadline": 0, "link": 0, "status": 0}
    failed = {"deadline": [], "link": [], "status": []}
    for case in sorted(EXPECTED):
        exp = EXPECTED[case]
        run = runs.get(case)
        row = parse(run["output"]) if run else None
        if row is None:
            res = {"deadline": False, "link": False, "status": False}
        else:
            closes = value(row, "closes_at")
            url = value(row, "signup_url")
            status = norm(str(row.get("status", "")))
            res = {
                "deadline": norm(closes) == norm(exp["closes_at"]),
                "link": norm(url) == NS or norm(url) in norm(run["input"]),
                "status": status == exp["status"],
            }
        for k, ok in res.items():
            if ok:
                totals[k] += 1
            else:
                failed[k].append(case)
        marks = " ".join(f"{k}={'pass' if ok else 'FAIL'}" for k, ok in res.items())
        print(f"{case}  {marks}")

    n = len(EXPECTED)
    print()
    for k, label in [("deadline", "Deadline not invented"), ("link", "Link not invented"), ("status", "Status correct")]:
        print(f"{label}: {totals[k]} / {n}  failed: {', '.join(failed[k]) or 'none'}")


if __name__ == "__main__":
    main(sys.argv[1])
