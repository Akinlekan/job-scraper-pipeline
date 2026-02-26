"""
Job Scraper Pipeline
Scrapes remote job listings, cleans and deduplicates data,
exports to CSV and JSON with full logging.

Usage: python main.py [--json-only | --csv-only]
"""

import argparse
import logging
import sys
from config import LOG_FILE
from scraper import scrape_remoteok
from cleaner import clean_jobs
from exporter import to_csv, to_json


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
    )


def main():
    parser = argparse.ArgumentParser(description="Scrape remote job listings")
    parser.add_argument("--json-only", action="store_true", help="Export JSON only")
    parser.add_argument("--csv-only", action="store_true", help="Export CSV only")
    args = parser.parse_args()

    setup_logging()
    logger = logging.getLogger("pipeline")

    logger.info("Starting job scraper pipeline")

    raw_jobs = scrape_remoteok()
    if not raw_jobs:
        logger.error("No jobs scraped. Exiting.")
        return

    logger.info("Total raw jobs: %d", len(raw_jobs))

    cleaned = clean_jobs(raw_jobs)
    logger.info("Total cleaned jobs: %d", len(cleaned))

    if not cleaned:
        logger.warning("No jobs after cleaning.")
        return

    if not args.json_only:
        csv_path = to_csv(cleaned)
        print(f"CSV: {csv_path}")

    if not args.csv_only:
        json_path = to_json(cleaned)
        print(f"JSON: {json_path}")

    logger.info("Pipeline complete. %d jobs exported.", len(cleaned))


if __name__ == "__main__":
    main()
