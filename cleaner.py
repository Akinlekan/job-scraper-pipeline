"""Data cleaning: normalize, deduplicate, filter."""

import logging
import re

logger = logging.getLogger(__name__)


def normalize(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    return text


def clean_jobs(jobs: list[dict]) -> list[dict]:
    """Normalize fields, remove duplicates, filter incomplete entries."""
    seen = set()
    cleaned = []
    removed = 0

    for job in jobs:
        title = normalize(job.get("title", ""))
        company = normalize(job.get("company", ""))

        if not title or not company:
            removed += 1
            continue

        key = (title.lower(), company.lower())
        if key in seen:
            removed += 1
            continue
        seen.add(key)

        cleaned.append({
            "title": title,
            "company": company,
            "location": normalize(job.get("location", "Remote")),
            "tags": job.get("tags", ""),
            "url": job.get("url", ""),
            "date": job.get("date", ""),
            "source": job.get("source", ""),
        })

    logger.info("Cleaning: %d in -> %d out (%d removed)", len(jobs), len(cleaned), removed)
    return cleaned
