"""Reproduce the public GitHub Activity extract or check the saved chronology."""
from datetime import datetime
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE / "results"
REPOS = [
    ("Okham-org/Operational-Unification-of-Gravity-Electromagnetism-and-Quantum-Dynamics", ("2d38031", "33197a8", "a7a1aac", "5a8e8e3")),
    ("openai/math", ("0364b3e", "5fb5af0", "c2ab1aa", "a2bbc6f")),
]
FIELDS = ("before", "after", "ref", "pushedAt", "pushType", "commitsCount")


def extract(path, repo, selected):
    html = Path(path).read_text()
    for block in re.findall(r'<script[^>]*type="application/json"[^>]*>(.*?)</script>', html, re.S):
        if 'activityList' not in block:
            continue
        items = json.loads(block)['payload']['activityList']['items']
        rows = [{key: row.get(key) for key in FIELDS} for row in items
                if (row.get("after") or row.get("before") or "").startswith(selected)]
        rows.sort(key=lambda i: i['pushedAt'])
        return dict(source="https://github.com/" + repo + "/activity", events=rows)
    raise ValueError("Activity list unavailable in saved page")


def stamp(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def check(records):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    commits = {x["sha"]: stamp(x["created_at"]) for x in json.loads((DATA/"commits.json").read_text())}
    earlier, later = json.loads((DATA/"pulls.json").read_text())
    events = {x["after"]: x for group in records for x in group["events"] if x["after"]}
    assert commits.keys() == events.keys()
    exact = next(k for k in commits if k.startswith("33197a8"))
    src, tip = later["head_sha"], later["merge_commit_sha"]
    assert earlier["merge_commit_sha"] == later["base_sha"] == events[tip]["before"]
    assert events[exact]["pushType"] == "push" and events[exact]["ref"] == "refs/heads/main"
    assert events[src]["pushType"] == "branch_creation"
    assert events[tip]["pushType"] == "pr_merge" and events[tip]["ref"] == "refs/heads/main"
    times = {key: stamp(row["pushedAt"]) for key, row in events.items()}
    assert times[tip] == stamp(later["merged_at"])
    assert times[src] < stamp(later["created_at"]) < times[tip]
    for label, delta, expected in [
        ("Commit timestamps", commits[src] - commits[exact], 232),
        ("OKHAM push to OpenAI branch creation", times[src] - times[exact], 1424),
        ("OKHAM push to PR opening", stamp(later["created_at"]) - times[exact], 1443),
        ("OKHAM push to main merge", times[tip] - times[exact], 1538),
    ]:
        assert delta.total_seconds() == expected
        print(label, delta)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        print(json.dumps([extract(path, *spec) for path, spec in zip(sys.argv[1:], REPOS)], indent=2))
    elif len(sys.argv) == 1:
        check(json.loads((DATA/"activity.json").read_text()))
    else:
        sys.exit("Pass two saved Activity HTML pages in OKHAM, OpenAI order or no arguments.")
