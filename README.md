# job-feed-starter (hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

- Tests: `pip install pytest && python -m pytest -q`
- API (no dependencies): `python app.py`, then open `http://localhost:8000/jobs?city=Pune&q=analyst`
  - `city`: any spelling or alias (`bangalore`, `PUNE`, `Gurgaon`)
  - `q`: case-insensitive text inside the job title
  - `fresher=false`: include all experience levels (default is fresher only)
  - Returns a JSON list, newest first.

- Page: `python build_feed.py` (writes `fresher.json`), then `python -m http.server` and open `http://localhost:8000/`. Deploys as-is to GitHub Pages (root folder) or Netlify.

Deploy API: `render.yaml` runs it on Render free tier (New > Blueprint, point at this repo). App reads `PORT`.

See `NOTES.md` for what broke and what changed.
