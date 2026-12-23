"""Run every row of test_cases.md and print PASS or FAIL."""
from datetime import date
from pathlib import Path

from leave_calculator import balance

for line in Path(__file__).with_name("test_cases.md").read_text().splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if not cells[0].isdigit():
        continue
    n, start, check, carried, taken, expected = cells[:6]
    got = balance(date.fromisoformat(start), date.fromisoformat(check), float(carried), float(taken))
    ok = "message" in expected.lower() if got is None else expected == f"{got:g}"
    print("PASS" if ok else "FAIL", "row", n, "- actual:", "date is before the start date" if got is None else f"{got:g}")
