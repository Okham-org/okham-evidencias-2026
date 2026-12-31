"""Check the disclosed output using public data and an independent model."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPLAY = HERE.parent / "schanuel/replay.py"


def check(ok, label):
    if not ok:
        raise SystemExit(f"FAILED {label}")


def intersect(size, excluded=(), other_kind=()):
    """Independent set-based filters for the initial records only."""
    active = {i for i in range(size) if i % 13}
    active.difference_update(excluded, other_kind)
    return [
        sorted((i for i in range(r, size, 96) if i in active and i % 7 == r % 7),
               reverse=True) if r < 96 else []
        for r in range(97)
    ]


def main():
    spec = importlib.util.spec_from_file_location("public_model", REPLAY)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    raw = model.ARCHIVE.read_bytes()
    check(hashlib.sha256(raw).hexdigest() == model.EXPECTED, "December archive")
    recorded = json.loads(raw)["results"]
    check(len(recorded) == 9, "paired entries")
    output = []
    observations = []
    for size in (1_000, 10_000, 50_000):
        # The December model uses an index per group and a sortable update key.
        _, both, _ = model.selections(size, 0)
        expected = intersect(size)
        for room in range(97):
            ids = [row[2] for row in both[room]]
            check(ids == expected[room], (room, size, "ordered IDs"))
            observations.append([str(size), str(room), str(len(ids)), " ".join(map(str, ids[:5]))])
        pages, digest, first = model.reconstruct(size)
        check(first == expected[1] and pages == 7261, (size, "initial query and pages"))
        trials = [r for r in recorded if r["rows"] == size]
        check(len(trials) == len({r["repeat"] for r in trials}) == 3, (size, "repeats"))
        for trial in trials:
            for key in ("python", "go"):
                data = trial[key]
                check((pages, digest) == (data["Pages"], data["Digest"]), (size, key))
        output.append(f"{size} rows | room 1 hits {len(first)} | {pages} pages | {digest} | matches 6 / 6")
        if size == 1000:
            check(first == [673, 1], "initial room 1")
            for label, kwargs in [("validity superseded", {"excluded": [673]}),
                                  ("kind context", {"other_kind": [673]})]:
                remaining = intersect(size, **kwargs)[1]
                check(remaining == [1], label)
                output.append(f"Control {label} leaves {remaining}")
        print(f"{size:,} records | 97 initial queries | {pages:,} pages | 6 archived matches")
    output.append("PASS 291 initial room checks and three complete page streams")
    for day in ("11", "22"):
        with (HERE / f"initial-{day}.csv").open(encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            check(next(reader) == ["rows", "room", "total", "first_five_ids"], (day, "headers"))
            check(list(reader) == observations, (day, "291 disclosed rows"))
    expected_text = []
    for day in ("11", "22"):
        expected_text.append(f"November {day} | retrospective replay")
        expected_text.extend(output)
    actual = (HERE / "recorded-output.txt").read_text(encoding="utf-8").splitlines()
    check(expected_text == actual, "both recorded summaries")
    print("PASS 291 public queries, 2 controls, 3 streams, 18 archived entries.")
    print("Both recorded summaries and both 291-row tables match. Private source code and timestamps were not checked.")


if __name__ == "__main__":
    main()
