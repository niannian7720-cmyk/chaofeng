"""Read-only skills.sh search adapter for hosts without npx. See upstream/sources.md #4."""
import argparse
import json
import urllib.parse
import urllib.request
import sys

def search(query):
    url = "https://skills.sh/api/search?" + urllib.parse.urlencode({"q": query})
    with urllib.request.urlopen(url, timeout=15) as response:
        items = json.loads(response.read(2000000))["skills"]
    if not isinstance(items, list):
        raise ValueError("unexpected catalog response")
    return [{k: item.get(k) for k in ("name", "source", "installs")} for item in items[:10]]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", type=str.strip)
    args = parser.parse_args()
    if not args.query:
        parser.error("empty query")
    try:
        print(json.dumps(search(args.query), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(f"Catalog unavailable ({exc}). Check GitHub separately.")
