"""Validate task-bound visual observations. Semantic judgment belongs to the reviewer."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = "source view context layout hierarchy typography color spacing mobile use avoid".split()


def template(task, categories):
    return {"task_id": task, "observations": [
        dict.fromkeys(FIELDS, "") | {"categories": [category]}
        for category in categories for _ in range(3)
    ], "chosen": "", "why": "", "directions": [], "comparison": ""}


def validate(data, task, categories, final=False):
    if not isinstance(data, dict) or data.get("task_id") != task:
        raise ValueError("Incorrect reference task")
    seen = set()
    counts = dict.fromkeys(categories, 0)
    for row in data["observations"]:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or
                row[k].strip().lower() in {"", "todo", "tbd", "n/a"} for k in FIELDS):
            raise ValueError("Complete every observation field")
        url = urlsplit(row["source"])
        key = (url.hostname, url.path.rstrip("/"))
        if url.scheme not in ("https", "http") or not url.hostname or url.username or key in seen:
            raise ValueError("Provide distinct direct HTTP(S) sources without credentials")
        seen.add(key)
        if not isinstance(row["categories"], list) or not row["categories"]:
            raise ValueError("Missing category")
        for category in set(row["categories"]):
            counts[category] += 1
    if not counts or min(counts.values()) < 3:
        raise ValueError(f"Need three distinct viewed references per category: {counts}")
    urls = {r["source"] for r in data["observations"]}
    if data["chosen"] not in urls or not isinstance(data["why"], str) or not data["why"].strip():
        raise ValueError("Select a reviewed source and explain its fit")
    if not isinstance(data["directions"], list) or not data["directions"]:
        raise ValueError("Map each proposed direction to a source and adaptation")
    for item in data["directions"]:
        if item["source"] not in urls or not item["adaptation"].strip():
            raise ValueError("Unsupported direction")
    if final and not data["comparison"].strip():
        raise ValueError("Compare the implementation with the chosen reference")
    return counts


def check(path, task, categories, final=False):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        counts = validate(data, task, categories, final)
        data.pop("comparison", None)
        digest = hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()
        marker = path.with_suffix(".reviewed")
        if final:
            if not marker.exists() or marker.read_text() != digest:
                raise ValueError("Run reference_review.py on the current observations and directions first")
        else:
            marker.write_text(digest)
        return {"passed": True, "detail": {"documented": counts, "visual_judgment_required": True}}
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        return {"passed": False, "detail": str(exc)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state_file", type=Path)
    args = parser.parse_args()
    state = json.loads(args.state_file.read_text(encoding="utf-8"))
    result = check(args.state_file.with_suffix(".references.json"), state["task_id"], state["categories"])
    print(json.dumps(result))
    raise SystemExit(0 if result["passed"] else 1)
