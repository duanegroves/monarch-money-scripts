"""CLI entry point for Voya transaction processor."""

import json
import os
from monarch_common.csv_writer import write_transactions_csv
from monarch_common.models import Transaction

from .config import get_output_file, get_transaction_files

def map_transaction_category(tx: dict) -> str:
    """Maps a raw JSON transaction to a category."""
    match tx.get("activityDescription"):
        case "Contribution":
            if tx.get("csourceLongName") == "Roth":
                return "Paychecks"
            else:
                return "Other Income"
        case "Fees":
            return "Financial Fees"
        case "Cash Earnings":
            return "Interest"
        case _:
            return tx.get("activityDescription")

def map_transaction(tx: dict) -> Transaction:
    """Transforms a raw JSON transaction into a Transaction dataclass."""
    return Transaction(
        date=tx.get("tradeDate", ""),
        merchant=tx.get("csourceLongName", ""),
        category=map_transaction_category(tx),
        account="Voya",
        original_statement=tx.get("ivLongName", ""),
        notes=", ".join(
            f"{key}: {tx.get(key)}" 
            for key in ["tranCode", "planId", "participantId", "ivId"] 
            if tx.get(key)
        ),
        amount=float(tx.get("cash", 0) or 0)
    )

def main() -> None:
    """Main entry point for the Voya transaction processor."""

    transactions = []
    for file_path in get_transaction_files():
        if os.path.exists(file_path):
            print(f"Processing {file_path}")
            with open(file_path) as f:
                data = json.load(f)
            transactions.extend([map_transaction(tx) for tx in data["ungroupedTransactions"]])
        else:
            print(f"Warning: {file_path} not found, skipping")

    if transactions:
        write_transactions_csv(transactions, get_output_file())
        print(f"✅ Wrote {len(transactions)} transactions to {get_output_file()}")
    else:
        print("❌ No transactions found to process")

if __name__ == "__main__":
    main()