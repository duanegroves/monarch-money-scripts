"""Configuration for Voya transaction processor."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_transaction_files() -> list[str]:
    """Get the list of transaction files from environment variables."""
    env_files = os.getenv("VOYA_TRANSACTION_FILES")
    if env_files:
        return [f.strip() for f in env_files.split(",")]

    # Default paths relative to this script
    data_dir = Path(__file__).parent / "../../data/input/voya"
    default_files = [
        str(data_dir / "transactions_0.json"),
        str(data_dir / "transactions_1.json"),
        str(data_dir / "transactions_2.json")
    ]
    return default_files


def get_output_file() -> str:
    """Get the output file path from environment variables."""
    default_path = Path(__file__).parent / "../../data/output/voya_401k_transactions.csv"
    return os.getenv("VOYA_TRANSACTION_CSV_FILE", default_path)
