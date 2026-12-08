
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
    """Normalize city names and handle aliases without case sensitivity."""
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Return the smallest accepted experience value."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def normalize_url(url):
    """Remove common tracking parameters from a job URL."""
    if not url:
        return ""

    parts = urlsplit(url.strip())

    tracking_params = {
        "fbclid",
        "gclid",
        "ref",
        "source",
    }

    clean_params = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_")
        and key.casefold() not in tracking_params
    ]

    return urlunsplit((
        parts.scheme.casefold(),
        parts.netloc.casefold(),
        parts.path.rstrip("/"),
        urlencode(sorted(clean_params)),
        ""
    ))


def dedupe(jobs):
    """Remove duplicate jobs using normalized job details and URLs."""
    seen = set()
    out = []

    for j in jobs:
        company = j["company"].strip().casefold()
        title = j["title"].strip().casefold()
        city = normalize_city(j["city"]).casefold()
        url = normalize_url(j.get("url", ""))

        key = (company, title, city, url)

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """
    Search jobs by city and role.
    Optionally restrict results to fresher-friendly jobs.
    Return newest jobs first.
    """

    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [
            dict(j, city=normalize_city(j["city"]))
            for j in dedupe(jobs)
        ]

    if city:
        selected_city = normalize_city(city).casefold()

        results = [
            job for job in results
            if job["city"].casefold() == selected_city
        ]

    if role_contains:
        keyword = role_contains.strip().casefold()

        results = [
            job for job in results
            if keyword in job["title"].casefold()
        ]

    results.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return results

