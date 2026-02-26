"""Scraper configuration: sources, headers, output settings."""

SOURCES = [
    {
        "name": "remoteok",
        "url": "https://remoteok.com/api",
        "type": "json_api",
    },
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/html",
}

OUTPUT_DIR = "output"
LOG_FILE = "scraper.log"
MAX_RETRIES = 3
REQUEST_DELAY = 2
