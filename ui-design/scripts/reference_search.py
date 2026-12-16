"""Shortlist only the requested sections. Links are leads, never evidence."""
from pathlib import Path
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1] / "design-library"
CATEGORIES = sorted(p.parent.name for p in ROOT.glob("*/index.tsv"))
SOURCES = {
    "homepage": "www.lapa.ninja", "footer": "www.footer.design",
    "mobile": "mobbin.com", "forms": "pageflows.com", "hero": "www.awwwards.com",
    "states": "design-system.service.gov.uk", "cards": "21st.dev",
}


def search(categories, query="", limit=5):
    terms = set(re.findall(r"\w+", query.casefold()))
    result = {}
    for category in dict.fromkeys(categories):
        if category not in CATEGORIES:
            raise ValueError("Unknown category: " + category)
        rows = []
        for line in (ROOT / category / "index.tsv").read_text(encoding="utf-8").splitlines():
            key, angle, url, preview = line.split("\t")
            score = len(terms.intersection(re.findall(r"\w+", (angle+" "+url).casefold())))
            rows.append(dict(id=key, angle=angle, url=url, preview=None if preview == "-" else preview, matches=score))
        result[category] = {
            "candidates": sorted(rows, key=lambda r: -r["matches"])[:limit],
            "discovery_query": f"site:{SOURCES.get(category, 'www.shadcnblocks.com')} {category} {query}".strip(),
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("categories", nargs="+", choices=CATEGORIES)
    parser.add_argument("--query", default="")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    print(json.dumps(search(args.categories, args.query, args.limit), indent=2))
