# Job Scraper Pipeline

Multi-module Python pipeline that scrapes remote job listings from public APIs, cleans and deduplicates the data, and exports to CSV and JSON.

## Architecture

```
main.py          - CLI entry point, orchestrates the pipeline
config.py        - Sources, headers, retry/delay settings
scraper.py       - Fetches data with retry logic and rate limiting
cleaner.py       - Normalizes text, removes duplicates, filters incomplete entries
exporter.py      - Exports to CSV and JSON in output/ directory
```

## Features

- Retry logic with exponential backoff on failed requests
- Rate limiting to respect server limits
- Data normalization (whitespace, encoding)
- Deduplication by (title, company) pair
- Structured logging to file and console
- CLI flags: `--csv-only`, `--json-only`

## Run

```bash
pip install -r requirements.txt
python main.py
python main.py --csv-only
python main.py --json-only
```

Output is saved in `output/jobs.csv` and `output/jobs.json`.

## Example output

```
title,company,location,tags,url,date,source
Senior Python Dev,Acme Inc,Remote,"python, api",https://...,2026-02-25,remoteok
```

## Tech

- Python 3, Requests, CSV, JSON, Logging, argparse
