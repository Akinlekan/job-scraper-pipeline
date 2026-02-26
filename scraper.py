"""Core scraping engine with retry logic and rate limiting."""

import time
import logging
import requests
from config import HEADERS, MAX_RETRIES, REQUEST_DELAY

logger = logging.getLogger(__name__)


def fetch_url(url: str, params: dict | None = None) -> requests.Response | None:
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(url, headers=HEADERS, params=params, timeout=15)
            resp.raise_for_status()
            logger.info("OK %s (attempt %d)", url, attempt)
            time.sleep(REQUEST_DELAY)
            return resp
        except requests.RequestException as e:
            logger.warning("Attempt %d failed for %s: %s", attempt, url, e)
            time.sleep(REQUEST_DELAY * attempt)
    logger.error("All %d attempts failed for %s", MAX_RETRIES, url)
    return None


def scrape_remoteok() -> list[dict]:
    """Scrape jobs from RemoteOK's public JSON API."""
    resp = fetch_url("https://remoteok.com/api")
    if not resp:
        return []
    data = resp.json()
    if isinstance(data, list) and len(data) > 1:
        data = data[1:]  # first item is metadata

    jobs = []
    for item in data:
        if not isinstance(item, dict):
            continue
        jobs.append({
            "title": item.get("position", "").strip(),
            "company": item.get("company", "").strip(),
            "location": item.get("location", "Remote"),
            "tags": ", ".join(item.get("tags", [])),
            "url": item.get("url", ""),
            "date": item.get("date", ""),
            "source": "remoteok",
        })
    logger.info("Scraped %d jobs from RemoteOK", len(jobs))
    return jobs
