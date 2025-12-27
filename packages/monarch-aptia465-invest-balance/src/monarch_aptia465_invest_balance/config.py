"""Configuration for Aptia465 invest processor."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_input_file() -> str:
    """Get the input JSON file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/input/aptia465-invest/balances.json"
    return os.getenv("APTIA465_INVEST_BALANCE_JSON_FILE", default_path)


def get_output_file() -> str:
    """Get the output CSV file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/output/aptia465_invest_balance_history.csv"
    return os.getenv("APTIA465_INVEST_BALANCE_CSV_FILE", default_path)


def get_account_name() -> str:
    """Get the account name from environment variables."""
    return os.getenv("APTIA465_INVEST_ACCOUNT_NAME", "My Account")
