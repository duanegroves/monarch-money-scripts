"""Configuration for Voya scraper."""

import os
from datetime import date, timedelta
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ============================================================
# Environment Variable Handling
# ============================================================

def get_plan_id() -> str:
    """Get the Voya plan ID from environment variables."""
    plan_id = os.getenv("VOYA_PLAN_ID")
    if not plan_id:
        raise ValueError("VOYA_PLAN_ID environment variable is required. Set it in your .env file.")
    return plan_id


def get_cookie_header() -> str:
    """Get the cookie header from environment variables."""
    cookie_header = os.getenv("VOYA_COOKIE_HEADER")
    if not cookie_header:
        raise ValueError(
            "VOYA_COOKIE_HEADER environment variable is required. "
            "Copy fresh cookies from browser DevTools after logging into Voya. "
            "WARNING: Cookie-based authentication is fragile and may break frequently."
        )
    return cookie_header


def get_account_name() -> str:
    """Get the account name from environment variables."""
    return os.getenv("VOYA_ACCOUNT_NAME", "Voya 401k")


def get_csv_file() -> str:
    """Get the output CSV file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/output/voya_401k_balances.csv"
    return os.getenv("VOYA_BALANCE_CSV_FILE", default_path)


def get_request_delay_seconds() -> int:
    """Get the request delay in seconds from environment variables."""
    return int(os.getenv("VOYA_REQUEST_DELAY_SECONDS", "1"))

# ============================================================
# Scraping Configuration
# ============================================================

# API only works for days from 2 years ago up to the day before today
today = date.today()
START_DATE = today - timedelta(days=1)  # Yesterday (day before today)
MIN_DATE = today - timedelta(days=730)  # 2 years ago (approximately 730 days)


# ============================================================
# API Configuration
# ============================================================

def get_voya_url() -> str:
    """Returns the Voya Personal Performance URL with plan ID."""
    plan_id = get_plan_id()
    return f"https://my.voya.com/epweb/personalPerformance.do?__plan__ID___={plan_id}"


def get_headers() -> dict[str, str]:
    """Returns headers with dynamic Referer based on PLAN_ID."""
    plan_id = get_plan_id()
    cookie_header = get_cookie_header()
    return {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
        "Cookie": cookie_header,
        "Origin": "https://my.voya.com",
        "Referer": f"https://my.voya.com/epweb/personalPerformance.do?__plan__ID___={plan_id}",
    }
