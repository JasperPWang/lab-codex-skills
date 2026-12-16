"""Summarize one unblinded task after independent review. No external calls."""
import argparse
import json
import statistics
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def label(value):
    return isinstance(value, str) and value.strip() and value == value.strip()


def scorecard(data):
    require(isinstance(data, dict) and label(data.get("task")), "missing task")
    repeats = data.get("repeats", 3)
    require(type(repeats) is int and repeats > 0, "invalid repeats")
    runs = data.get("runs")
    require(isinstance(runs, list), "expected runs list")

    groups = {arm: {} for arm in "ABC"}
    ids = set()
    probe_names = None
    flagged = []
    for run in runs:
        require(isinstance(run, dict), "invalid run")
        rid = run.get("id")
        require(label(rid) and rid not in ids, f"missing or duplicate id: {rid}")
        ids.add(rid)
        arm, rep = run.get("arm"), run.get("rep")
        require(isinstance(arm, str) and arm in groups, f"{rid}: invalid arm")
        require(type(rep) is int and 1 <= rep <= repeats, f"{rid}: invalid rep")
        require(rep not in groups[arm], f"{rid}: duplicate {arm}/{rep}")
        groups[arm][rep] = run
        if run.get("audit") != "clean":
            flagged.append(f"{rid}: {run.get('audit', 'unknown')}")
        score = run.get("score")
        require(type(score) in (int, float) and 0 <= score <= 100, f"{rid}: invalid score")
        for name in ("passed", "hard_fail"):
            require(type(run.get(name)) is bool, f"{rid}: invalid {name}")
        require(not (run["passed"] and run["hard_fail"]), f"{rid}: hard failure cannot pass")
        probes = run.get("probes")
        require(isinstance(probes, dict) and all(label(k) and type(v) is bool
                for k, v in probes.items()), f"{rid}: invalid probes")
        if probe_names is None:
            probe_names = sorted(probes)
        require(sorted(probes) == probe_names, f"{rid}: inconsistent probes")

    require(not flagged, "audit not clean: " + ", ".join(flagged))
    require(len(runs) == repeats * 3, "incomplete A/B/C replicates")
    summary = {}
    for arm, group in groups.items():
        rows = list(group.values())
        scores = [r["score"] for r in rows]
        summary[arm] = {
            "n": len(rows),
            "passed": sum(r["passed"] for r in rows),
            "hard_failures": sum(r["hard_fail"] for r in rows),
            "median": statistics.median(scores),
            "range": [min(scores), max(scores)],
            "probe_pass_counts": {p: sum(r["probes"][p] for r in rows) for p in probe_names},
        }
    deltas = {
        "A-" + arm: [groups["A"][i]["score"] - groups[arm][i]["score"]
                     for i in range(1, repeats + 1)]
        for arm in "BC"
    }
    return {"task": data["task"], "arms": summary, "paired_score_deltas": deltas}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    try:
        result = scorecard(json.loads(args.path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        print(f"Invalid evaluation: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
