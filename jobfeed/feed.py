"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re
from urllib.parse import urlsplit

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _norm(text):
    return " ".join(str(text).lower().split())

def _clean_url(url):
    """URL without query string/fragment, so ?utm_source=... copies match."""
    parts = urlsplit(url.strip())
    return f"{parts.scheme}://{parts.netloc.lower()}{parts.path.rstrip('/')}"

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case,
    or the same URL once tracking params are stripped). Keeps the first copy."""
    seen, out = set(), []
    for j in jobs:
        keys = [("post", _norm(j["company"]), _norm(j["title"]), normalize_city(j["city"]).lower())]
        if j.get("url"):
            keys.append(("url", _clean_url(j["url"])))
        if not any(k in seen for k in keys):
            out.append(j)
        seen.update(keys)
    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean feed filtered by city (aliases/case ignored) and a title substring
    (case ignored), newest first. Set fresher_only=False to include all levels."""
    want_city = normalize_city(city).lower() if city and city.strip() else None
    want_role = _norm(role_contains) if role_contains and role_contains.strip() else None
    out = []
    for j in dedupe(jobs):
        if fresher_only and not is_fresher(j):
            continue
        j = dict(j, city=normalize_city(j["city"]))
        if want_city and j["city"].lower() != want_city:
            continue
        if want_role and want_role not in _norm(j["title"]):
            continue
        out.append(j)
    return sorted(out, key=lambda j: (j["posted_on"], j["id"]), reverse=True)
