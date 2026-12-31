"""Reconstruct the archived synthetic page streams. Standard library only."""
import hashlib
import json
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "evidence/december-12/memory-phase-1-2-results.json"
EXPECTED = "6c37a7efcd7a91db9f9f0fcaa4a5c02de95b6b7707164235a6e3c4b5f69bc3c6"
SIZES = (1_000, 10_000, 50_000)


def selections(size, stage):
    """Build sorted results for active tags, intersections and title prefixes."""
    tags, both, prefixes = [[[] for _ in range(97)] for _ in range(3)]
    for i in range(size):
        # The fixture contains only current notes. Every thirteenth ID is archived.
        if i % 13 == 0:
            continue
        touched = stage > 0 and i < 1_000
        # The second update changes the tag, retaining the original title prefix.
        room = (i + int(touched and stage == 2)) % 96
        # February updates outrank January entries. Ties use descending record ID.
        rank = (touched, i % 60 if touched else i // 3, i, 1 + stage if touched else 1)
        tags[room].append(rank)
        if i % 7 == room % 7:
            both[room].append(rank)
        prefixes[i % 96].append(rank)
    for group in (tags, both, prefixes):
        for rows in group:
            rows.sort(reverse=True)
    return tags, both, prefixes


def reconstruct(size):
    rooms = list(range(97))  # 96 populated room labels and one empty control
    random.Random(44).shuffle(rooms)
    digest = hashlib.sha256()
    pages = 0

    def emit(rows, offset=0):
        nonlocal pages
        fields = [str(len(rows))]
        fields.extend(f"{i:09d}:{rev}" for _, _, i, rev in rows[offset:offset + 5])
        digest.update(("|".join(fields) + "\n").encode("ascii"))
        pages += 1

    tags, both, prefixes = selections(size, 0)
    example = [item[2] for item in both[1]]
    for room in rooms:
        emit(tags[room])
    # Original workload order. Direct, mixed and repeat read the same tag view.
    workloads = (tags, both, tags, tags, both, prefixes)
    for index, group in enumerate(workloads):
        for j in range(1_000):
            emit(group[1 if index == 3 else rooms[j % 97]])
    for stage in (1, 2):
        groups = selections(size, stage)
        for room in rooms:
            for group in groups:
                for offset in (0, 5):
                    emit(group[room], offset)
    return pages, digest.hexdigest(), example


def main():
    raw = ARCHIVE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("Archive SHA-256 mismatch")
    print("Archive SHA-256", EXPECTED)
    recorded = json.loads(raw)["results"]
    if len(recorded) != 9:
        raise SystemExit("Expected nine paired results")
    checks = 0
    for size in SIZES:
        trials = [r for r in recorded if r["rows"] == size]
        if len(trials) != 3 or len({r["repeat"] for r in trials}) != 3:
            raise SystemExit(f"Unexpected repeats for {size}")
        pages, digest, example = reconstruct(size)
        if pages != 7_261 or (size == 1_000 and example != [673, 1]):
            raise SystemExit(f"Unexpected page count or example for {size}")
        for row in trials:
            for implementation in ("python", "go"):
                data = row[implementation]
                if (pages, digest) != (data["Pages"], data["Digest"]):
                    raise SystemExit(f"Mismatch at {size}, repeat {row['repeat']}, {implementation}")
                checks += 1
        print(f"{size} rows | initial room 1 and part 1: {len(example)} hits | first IDs: {example[:4]}")
        print(f"  {pages} pages | {digest} | 6/6 matches")
    print(f"PASS: {checks}/18 archived page counts and digests, 3 distinct streams")


if __name__ == "__main__":
    main()
