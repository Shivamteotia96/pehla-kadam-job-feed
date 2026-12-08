"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    """Normalize city spelling, whitespace, capitalization, and known aliases."""
    c = " ".join(city.strip().split())
    if not c:
        return c
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = str(experience).lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def _canonical_url(url):
    """Remove tracking query parameters so tracking links compare equally."""
    if not url:
        return ""
    parts = urlsplit(url.strip())
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_")
        and key.casefold() not in {"fbclid", "gclid", "ref", "source"}
    ]
    return urlunsplit((parts.scheme.casefold(), parts.netloc.casefold(), parts.path.rstrip("/"), urlencode(query), ""))


def dedupe(jobs):
    """Remove repeated posts using case-insensitive company/title/city identity."""
    seen, out = set(), []
    for j in jobs:
        company = " ".join(str(j.get("company", "")).split()).casefold()
        title = " ".join(str(j.get("title", "")).split()).casefold()
        city = normalize_city(str(j.get("city", ""))).casefold()
        # Include a canonical URL as a fallback identity when descriptive fields
        # are incomplete; tracking-only URL differences never create duplicates.
        key = (company, title, city)
        if not all(key):
            key += (_canonical_url(j.get("url", "")),)
        if key not in seen:
            seen.add(key)
            out.append(j)
    return out


def fresher_feed(jobs):
    """Return deduplicated fresher posts with normalized city names."""
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and title substring, newest posts first."""
    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j.get("city", ""))) for j in dedupe(jobs)
    ]
    if city:
        wanted_city = normalize_city(city).casefold()
        results = [j for j in results if j.get("city", "").casefold() == wanted_city]
    if role_contains:
        needle = role_contains.strip().casefold()
        results = [j for j in results if needle in j.get("title", "").casefold()]
    return sorted(results, key=lambda j: str(j.get("posted_on", "")), reverse=True)
