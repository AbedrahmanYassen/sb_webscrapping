# SeleniumBase Web Scrapers

A collection of web scraping scripts built with [SeleniumBase](https://seleniumbase.io/), featuring advanced techniques like Undetected-Chromedriver (UC) mode to bypass bot detection and CDP (Chrome DevTools Protocol) for enhanced automation.

## Features

- **Google Maps Scraper**: Extract business names, addresses, and phone numbers based on search queries.
- **Wafi Scraper**: Scrape product lists from e-commerce sites (e.g., wafi4.com).
- **Anti-Detection**: Utilizes `uc=True` mode and `ad_block=True` to minimize bot detection and improve performance.
- **CSV Export**: Utility functions to save scraped data into structured CSV files.

## Project Structure

- `google_maps_scraper.py`: The primary Google Maps scraper that extracts Name, Location, and Phone.
- `google_maps_jewellery_scrapper.py`: A variant of the Google Maps scraper (extracts Name and URL).
- `wafi_scraper.py`: Scraper for `wafi4.com` categories.
- `dict_to_csv.py`: Helper functions (`store_to_csv`, `list_to_csv`, `map_to_csv`) for data persistence.
- `utils.py`: Common utilities like phone number validation.
- `pyproject.toml`: Project metadata and dependencies.

## Prerequisites

- **Python**: 3.13 or higher
- **Browser**: Google Chrome installed

## Installation

This project uses `uv` for package management, but you can also use `pip`.

### Using uv (Recommended)

```bash
# Install dependencies
uv sync
```

### Using pip

```bash
pip install seleniumbase
```

## Usage

### 1. Google Maps Scraper
Extracts detailed business information. You can modify the `search_query` at the bottom of the script.

```bash
python google_maps_scraper.py
```

### 2. Wafi E-commerce Scraper
Scrapes product names from specific categories.

```bash
python wafi_scraper.py
```

### 3. CSV Utilities
The `dict_to_csv.py` provides flexible ways to save your data:
- `list_to_csv(data, filename)`: Saves a list of lists or a flat list.
- `map_to_csv(data_map, filename)`: Saves a dictionary with a specific column name and list of values.
- `store_to_csv(data, filename)`: Saves a list of dictionaries.

## Configuration

The scrapers are configured to run in **Undetected-Chromedriver (UC) mode** by default:
- `with SB(uc=True, test=True) as sb:`
- Some scripts also use `ad_block=True` to speed up loading by blocking advertisements.

## Output

Results are typically saved in the root directory as:
- `google_maps_results.csv`
- `wafi.csv`
- `users.csv` / `products.csv` (from examples)

## Disclaimer

These scripts are for educational purposes. Always respect the `robots.txt` and Terms of Service of the websites you scrape.
