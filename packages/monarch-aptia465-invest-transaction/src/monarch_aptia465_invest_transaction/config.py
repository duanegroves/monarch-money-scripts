"""Configuration for Aptia465 invest transaction processor."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_input_file() -> str:
    """Get the input CSV file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/input/aptia465-invest/transactions.json"
    return os.getenv("APTIA465_INVEST_TRANSACTION_JSON_FILE", default_path)


def get_output_file() -> str:
    """Get the output CSV file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/output/aptia465_invest_transactions.csv"
    return os.getenv("APTIA465_INVEST_TRANSACTION_CSV_FILE", default_path)


def get_account_name() -> str:
    """Get the account name from environment variables."""
    return os.getenv("APTIA465_INVEST_ACCOUNT_NAME", "My Account")
