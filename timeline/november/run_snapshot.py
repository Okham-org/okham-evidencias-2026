"""Replay a private Memory snapshot using a trusted local benchmark.

The default public check is verify.py. This optional script requires the
historical sources, imports local Python modules and creates temporary stores.
"""
import argparse
import csv
from contextlib import closing
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import sys
import tempfile

ARCHIVE = Path(__file__).resolve().parents[2] / "evidence/december-12/memory-phase-1-2-results.json"


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def verify_source(p, expected):
    require(hashlib.sha256(p.read_bytes()).hexdigest() == expected, str(p))


def select(store, room, mode, offset=0):
    # The November engine has no dedicated fast paths. Issue the equivalent
    # queries through its own search method for all workloads.
    if mode == "prefix":
        return store.search(query=f"district{room:03d}", limit=5, offset=offset)
    criteria = dict(kind="note", status="active", tag=f"room-{room}")
    if mode in ("direct_intersection", "intersection"):
        criteria["component"] = f"part-{room % 7}"
    return store.search(**criteria, limit=5, offset=offset)


def run_size(Store, benchmark, reference, size, observed):
    fixture = benchmark.fixture(size, 1000)
    rows, rooms = fixture["rows"], fixture["rooms"]
    with tempfile.TemporaryDirectory() as d, closing(Store(d)) as store:
        store.records = {row["id"]: row for row in rows}
        store._reindex()
        for room in range(97):
            expected = [i for i in range(size - 1, -1, -1)
                        if i % 96 == room and i % 7 == room % 7 and i % 13 != 0]
            actual = select(store, room, "intersection")
            observed.append([size, room, actual["total"],
                             " ".join(str(int(r["id"])) for r in actual["results"])])
            require(actual["total"] == len(expected), (size, room, "count"))
            require([int(r["id"]) for r in actual["results"]] == expected[:5],
                    (size, room, "IDs"))
        first = select(store, 1, "intersection")
        stream = hashlib.sha256()
        pages = 0

        def page(r, mode, offset=0):
            nonlocal pages
            benchmark.digest(stream, select(store, r, mode, offset))
            pages += 1

        for room in rooms:
            page(room, "first")
        for mode in ("direct", "direct_intersection", "mixed", "repeat", "intersection", "prefix"):
            for j in range(1000):
                page(1 if mode == "repeat" else rooms[j % 97], mode)
        # Reproduce the two December edits. The early _index lacks compare,
        # an optional optimization, so remove and reinsert each updated row.
        for change_tag in (False, True):
            for i in range(1000):
                old = rows[i]
                new = dict(old, revision=old["revision"] + 1,
                           updated_at=f"2026-02-01T00:00:{i % 60:02d}+00:00")
                if change_tag:
                    new.update(tags=[f"room-{(i + 1) % 96}"], title=f"Revised district{i % 96:03d}x")
                store._index(old, remove=True)
                rows[i] = store.records[new["id"]] = new
                store._index(new)
            for room in rooms:
                for mode in ("mixed", "intersection", "prefix"):
                    for offset in (0, 5):
                        page(room, mode, offset)
        matches = sum((x[k]["Digest"], x[k]["Pages"]) == (stream.hexdigest(), pages)
                      for x in reference["results"] if x["rows"] == size for k in ("python", "go"))
        print(size, "rows | room 1 hits", first["total"], "|", pages, "pages |",
              stream.hexdigest(), "| matches", matches, "/ 6", flush=True)
        require(matches == 6 and pages == 7261, "December digest or page count mismatch")
        if size == 1000:
            for field, value in [("validity", "superseded"), ("kind", "context")]:
                store.records = {row["id"]: row for row in benchmark.fixture(1000, 1000)["rows"]}
                store.records["000000673"][field] = value
                store._reindex()
                remaining = [int(x["id"]) for x in select(store, 1, "intersection")["results"]]
                require(remaining == [1], (field, remaining))
                print("Control", field, value, "leaves", remaining, flush=True)


def worker(day, src, benchmark_path, csv_file):
    verify_source(ARCHIVE, "6c37a7efcd7a91db9f9f0fcaa4a5c02de95b6b7707164235a6e3c4b5f69bc3c6")
    print("November", day, "| retrospective replay", flush=True)
    sys.path.insert(0, str(src))
    from store import Store
    require(Path(inspect.getfile(Store)).resolve() == (src / "store.py").resolve(), "import")
    spec = importlib.util.spec_from_file_location("benchmark", benchmark_path)
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    observed = []
    for size in (1000, 10000, 50000):
        run_size(Store, b, json.loads(ARCHIVE.read_bytes()), size, observed)
    if csv_file:
        with csv_file.open("x", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["rows", "room", "total", "first_five_ids"])
            writer.writerows(observed)
    print("PASS 291 initial room checks and three complete page streams", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", required=True, choices=["11", "22"])
    parser.add_argument("--source", required=True, type=Path, help="Trusted directory containing store.py and dependencies")
    parser.add_argument("--benchmark", required=True, type=Path, help="Trusted December compare.py")
    parser.add_argument("--initial-csv", type=Path, help="New output file for the 291 initial observations")
    args = parser.parse_args()
    worker(args.snapshot, args.source.resolve(), args.benchmark.resolve(), args.initial_csv)
