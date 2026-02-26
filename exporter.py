"""Export cleaned job data to CSV and JSON."""

import csv
import json
import os
import logging
from config import OUTPUT_DIR

logger = logging.getLogger(__name__)

FIELDS = ["title", "company", "location", "tags", "url", "date", "source"]


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def to_csv(jobs: list[dict], filename: str = "jobs.csv") -> str:
    ensure_output_dir()
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(jobs)
    logger.info("Exported %d jobs to %s", len(jobs), path)
    return path


def to_json(jobs: list[dict], filename: str = "jobs.json") -> str:
    ensure_output_dir()
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(jobs, f, indent=2, ensure_ascii=False)
    logger.info("Exported %d jobs to %s", len(jobs), path)
    return path
