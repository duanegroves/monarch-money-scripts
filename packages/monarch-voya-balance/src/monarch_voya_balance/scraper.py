"""Voya-specific scraping logic."""

import re
import time
from datetime import date, timedelta

import requests
from bs4 import BeautifulSoup
from monarch_common.formatters import parse_dollar_amount

from .config import (
    REQUEST_DELAY_SECONDS,
    get_headers,
    get_voya_url,
)


def build_daily_form(d: date) -> dict[str, str]:
    """
    Builds form data as application/x-www-form-urlencoded (like browser).

    IMPORTANT:
    - from date == to date (single day query)
    - Day values MUST be zero-padded (e.g., "08" not "8")
    - Month values should be zero-padded too (e.g., "01" not "1")
    """
    return {
        "displayOption": "customize",
        "fromMonth": f"{d.month:02d}",
        "fromDay": f"{d.day:02d}",
        "fromYear": str(d.year),
        "toMonth": f"{d.month:02d}",
        "toDay": f"{d.day:02d}",
        "toYear": str(d.year),
    }


def parse_closing_balance(html: str, expected_date: date) -> float | None:
    """
    Extracts the 'Closing Value On <date>' amount from the page.
    Also verifies the date matches what we requested.

    Returns:
        Balance as float, or None if not found
    """
    soup = BeautifulSoup(html, "html.parser")

    # Find the <th> tag that contains "Closing Value On" in its text
    # (handles cases where <th> has nested elements like <span>)
    label = None
    for th in soup.find_all("th"):
        th_text = th.get_text(strip=True)
        if th_text and re.search(r"Closing Value On", th_text, re.IGNORECASE):
            label = th
            # Extract the date from the label to verify it matches
            date_match = re.search(
                r"Closing Value On\s+(\w+\s+\d{1,2},\s+\d{4})",
                th_text,
                re.IGNORECASE,
            )
            if date_match:
                response_date_str = date_match.group(1)
                print(f"   Response shows: Closing Value On {response_date_str}")
            break

    if not label:
        print(f"   No closing balance label found for {expected_date}")
        return None

    value_cell = label.find_next("td")
    if not value_cell:
        print(f"   No value cell found after closing balance label for {expected_date}")
        return None

    balance_text = value_cell.get_text(strip=True)
    try:
        balance = parse_dollar_amount(balance_text)
        return balance
    except ValueError as e:
        print(f"   Failed to parse balance amount '{balance_text}' for {expected_date}: {e}")
        return None


def detect_session_error(html: str) -> bool:
    """
    Detects if the response indicates a session error.

    Returns:
        True if session is expired/invalid
    """
    html_lower = html.lower()

    # Check for common session timeout patterns
    if "session timeout" in html_lower:
        return True

    if "login" in html_lower and ("timeout" in html_lower or "expired" in html_lower):
        return True

    return False


def detect_system_error(html: str) -> bool:
    """
    Detects if the response indicates a system error.

    Returns:
        True if system error detected
    """
    return "System Failure" in html or "Sorry for the Interruption" in html


def save_debug_html(html: str, d: date, prefix: str = "failed") -> None:
    """
    Saves HTML response to a debug file.

    Args:
        html: HTML content to save
        d: Date associated with the request
        prefix: Filename prefix (e.g., "failed", "error")
    """
    debug_file = f"debug_{prefix}_{d.isoformat()}.html"
    with open(debug_file, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"   💾 Saved response to {debug_file} ({len(html)} bytes)")


def fetch_balance_for_day(d: date) -> float | None:
    """
    Fetches the closing balance for a single day from Voya.

    Args:
        d: Date to fetch balance for

    Returns:
        Balance as float, or None if fetch failed
    """
    print(f"Fetching balance for {d}")
    url = get_voya_url()
    form = build_daily_form(d)

    try:
        r = requests.post(url, headers=get_headers(), data=form, timeout=30)
    except requests.RequestException as e:
        print(f"❌ Network error for {d}: {e}")
        return None

    if r.status_code != 200:
        print(f"❌ HTTP {r.status_code} for {d}")
        return None

    # Check for session errors
    if detect_session_error(r.text):
        print("❌ Session expired! Please update COOKIE_HEADER with fresh cookies.")
        return None

    # Check for system errors
    if detect_system_error(r.text):
        print(
            f"⚠️  Server error for {d} - System Failure page returned "
            f"(may be rate limited or date unavailable)"
        )
        save_debug_html(r.text, d, prefix="system_error")
        return None

    # Try to parse the balance
    balance = parse_closing_balance(r.text, d)
    if balance is None:
        print(f"⚠️  Failed to parse balance from response for {d}")
        save_debug_html(r.text, d, prefix="parse_failed")

    return balance


def fetch_daily_balances(
    start_date: date,
    min_date: date,
) -> dict[str, float]:
    """
    Walks backward day-by-day from start_date to min_date.

    Args:
        start_date: Most recent date to fetch (typically yesterday)
        min_date: Oldest date to fetch (typically 2 years ago)

    Returns:
        Dictionary mapping "YYYY-MM-DD" to balance amounts
    """
    balances = {}
    d = start_date

    print(f"Fetching balances from {start_date} back to {min_date}...")
    print(f"This will make approximately {(start_date - min_date).days + 1} requests.")
    print()

    while d >= min_date:
        date_str = d.isoformat()

        balance = fetch_balance_for_day(d)
        if balance is None:
            print(f"⚠️  Failed to fetch {d}, stopping here.")
            break
        else:
            print(f"✓ {d} -> ${balance:,.2f}")

        balances[date_str] = balance

        time.sleep(REQUEST_DELAY_SECONDS)
        d -= timedelta(days=1)

    return balances
