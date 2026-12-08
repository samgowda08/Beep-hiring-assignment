"""Write fresher.json (clean fresher feed, newest first) for the static page in index.html.
Run: python build_feed.py"""
import json
from pathlib import Path
from jobfeed.feed import load, search

root = Path(__file__).parent
feed = search(load(root / "data" / "jobs.json"))
(root / "fresher.json").write_text(json.dumps(feed, indent=1))
print(f"wrote {len(feed)} jobs to fresher.json")
