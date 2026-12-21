"""Generate and grade a small synthetic evidence-selection exercise. Python 3.9+."""
import argparse
import json
import random
from pathlib import Path
from statistics import mean


def cases(seed):
    """Yield (public input, private expected choices) pairs for one fixed seed."""
    rng = random.Random(seed)
    patterns = [(True, True)] * 3 + [(False, True), (True, False), (False, False)]
    rng.shuffle(patterns)
    for number, present in enumerate(patterns, 1):
        target = {
            "service": rng.choice(["search", "catalogue", "profile"]),
            "region": rng.choice(["west", "north", "east"]),
            "window": f"run-{rng.randrange(100, 900)}",
            "workload": rng.choice(["browse", "mixed", "checkout"]),
            "metric": "p99_ms",
        }
        before, after = rng.sample(range(1, 99), 2)
        versions = {"baseline": f"v{before}", "candidate": f"v{after}"}
        cards = []
        for include, version in zip(present, versions.values()):
            ideal = dict(target, version=version)
            if include:
                cards.append(ideal)
            alternatives = {"service": "billing", "region": "south",
                            "window": "previous", "workload": "synthetic",
                            "metric": "mean_ms"}
            for field in rng.sample(list(alternatives), 3):
                cards.append(dict(ideal, **{field: alternatives[field]}))
        cards.append(dict(target, version="experimental"))
        rng.shuffle(cards)
        ids = rng.sample(range(100, 1000), len(cards))
        for card, value in zip(cards, ids):
            card["id"] = f"R{value}"
        expected = {}
        for (role, version), include in zip(versions.items(), present):
            matches = [c["id"] for c in cards if c["version"] == version
                       and all(c[k] == v for k, v in target.items())]
            assert len(matches) == int(include)
            expected[role] = matches[0] if matches else None
        case = {"case": f"C{number}", "target": target,
                "versions": versions, "cards": cards}
        yield case, expected


def grade(seed, submissions):
    if not isinstance(submissions, dict):
        raise ValueError("Supply a JSON object keyed by case ID")
    results = []
    extra = set(submissions)
    for case, expected in cases(seed):
        key = case["case"]
        extra.discard(key)
        answer = submissions.get(key)
        valid = (isinstance(answer, dict) and set(answer) == set(expected)
                 and all(v is None or isinstance(v, str) for v in answer.values()))
        parts = {"format": 10 if valid else 0, "baseline": 0, "candidate": 0}
        if valid:
            for role in expected:
                parts[role] = 45 if answer[role] == expected[role] else 0
        results.append({"case": key, "points": parts, "total": sum(parts.values()),
                        "missing": key not in submissions})
    if extra:
        raise ValueError(f"Unexpected case IDs: {sorted(extra)}")
    return {"seed": seed, "cases": results,
            "score": round(mean(r["total"] for r in results), 2),
            "all_correct": all(r["total"] == 100 for r in results)}


def unique_keys(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError(f"Duplicate key {k!r}")
        obj[k] = v
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["cases", "grade"])
    parser.add_argument("seed", type=int)
    parser.add_argument("results", nargs="?", type=Path)
    args = parser.parse_args()
    if args.action == "cases":
        if args.results:
            parser.error("cases takes only a seed")
        for item, _ in cases(args.seed):
            print(json.dumps(item))
    else:
        if not args.results:
            parser.error("grade needs a results file")
        try:
            submissions = json.loads(args.results.read_text(encoding="utf-8"),
                                     object_pairs_hook=unique_keys)
            print(json.dumps(grade(args.seed, submissions), indent=2))
        except (OSError, ValueError) as error:
            parser.error(str(error))
