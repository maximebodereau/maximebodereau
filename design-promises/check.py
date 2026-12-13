"""Compare illustrative policies with independently supplied expected outcomes."""
import json
import sys
from pathlib import Path

FIELDS = {
    "recovery": {"photos": bool, "roles": bool},
    "status": {"color": bool, "cue": bool},
    "selection": {"before": int, "after": int, "sameId": bool},
}


def evaluate(kind, facts):
    if kind not in FIELDS or type(facts) is not dict or facts.keys() != FIELDS[kind].keys():
        raise ValueError(f"Unknown rule or incorrect fields for {kind}")
    for key, typ in FIELDS[kind].items():
        value = facts[key]
        if type(value) is not typ or (typ is int and value < 0):
            raise ValueError(f"Invalid observation for {key}")
    if kind == "recovery":
        return facts["photos"], facts["photos"] and facts["roles"]
    if kind == "status":
        return facts["color"] or facts["cue"], facts["cue"]
    return facts["before"] == facts["after"], facts["sameId"]


def check(rows):
    if type(rows) is not list or not rows:
        raise ValueError("Provide a nonempty array")
    seen = set()
    errors = 0
    for row in rows:
        if type(row) is not dict or set(row) != {"id", "kind", "facts", "expected"}:
            raise ValueError("Invalid case structure")
        name = row["id"]
        if type(name) is not str or not name.strip() or name in seen or type(row["expected"]) is not bool:
            raise ValueError("Provide unique IDs and boolean expectations")
        seen.add(name)
        a, b = evaluate(row["kind"], row["facts"])
        mismatch = b != row["expected"]
        errors += mismatch
        print(name, f"A={a} B={b}", "DIFFER" if a != b else "", "MISMATCH" if mismatch else "OK")
    return int(errors > 0)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: python3 check.py CASES.json")
        sys.exit(check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
    except (OSError, ValueError, TypeError) as error:
        print(error, file=sys.stderr)
        sys.exit(2)
