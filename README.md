# Production-Grade Web Scraper & Automation System

## Overview

A small, maintainable web-scraping project that uses Playwright to scrape book data from websites and export results to CSV and JSON. The project is structured for clarity and easy extension.

## Features

- Asynchronous browser automation with Playwright.
- Extracts item data (title, price) and exports to `data/output.csv` and `data/output.json`.
- Configurable settings in `scraper/config.py` (target URL, timeouts, headless mode).
- Simple, testable modules: `browser.py`, `scraper.py`, `parser.py`, `exporter.py`.

## Use Cases

- One-off data collection for analysis or reporting.
- Lightweight pipeline for periodic scraping (extendable for scheduling).
- Educational example for Playwright-based scraping and exporting data.

## Prerequisites

- Python 3.9+ (use a virtual environment)
- The project dependencies (Playwright, pandas)

## Quickstart

1. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install Playwright browsers (required once):

   ```bash
   playwright install
   ```

4. Run the scraper:

   ```bash
   python main.py
   ```

## Outputs

- `data/output.csv` — CSV export of scraped items.
- `data/output.json` — JSON export (array of records).

## Configuration

Edit `scraper/config.py` to change:

- `TARGET_URL` — page to scrape
- `HEADLESS` — set to `False` to see the browser window while debugging
- `TIMEOUT` — navigation timeout (milliseconds)

## Troubleshooting

- If Playwright complains about missing browser executables, run `playwright install`.
- If the scraper returns 0 items, set `HEADLESS = False` and rerun to visually inspect selectors, or verify selectors in `scraper/scraper.py`.

## Extending the project

- Add pagination and rate-limiting.
- Implement retries and robust error handling around network actions.
- Add scheduling (cron, Windows Task Scheduler, or GitHub Actions) for periodic runs.

