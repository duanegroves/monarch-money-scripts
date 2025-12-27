"""CSV reading and writing utilities for Monarch Money format."""

import csv
from typing import Dict, List

from .models import Transaction


def read_balance_history_csv(filename: str) -> Dict[str, float]:
    """
    Reads existing balance history CSV and returns:
        { "YYYY-MM-DD": balance }
    """
    balances: Dict[str, float] = {}
    try:
        with open(filename, "r", newline="") as f:
            reader = csv.reader(f)
            next(reader)  # Skip header
            for row in reader:
                if len(row) >= 2:
                    date_str = row[0]
                    try:
                        balance = float(row[1])
                        balances[date_str] = balance
                    except ValueError:
                        continue
    except FileNotFoundError:
        pass  # File doesn't exist yet, that's fine
    return balances


def write_balance_history_csv(
    account_name: str,
    balances_by_date: Dict[str, float],
    filename: str,
) -> None:
    """
    Writes a Monarch-compatible balance history CSV.
    
    Format: Date, Balance, Account
    
    Args:
        account_name: Name of the account (e.g., "Voya 401k")
        balances_by_date: Dictionary mapping "YYYY-MM-DD" to balance amounts
        filename: Output CSV filename
    """
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Balance", "Account"])

        for date_str in sorted(balances_by_date.keys()):
            writer.writerow([
                date_str,
                f"{balances_by_date[date_str]:.2f}",
                account_name,
            ])


def read_transactions_csv(filename: str) -> List[Transaction]:
    """
    Reads existing transactions CSV and returns a list of Transaction objects.
    
    Expected format: Date, Merchant, Category, Account, Original Statement, Notes, Amount
    """
    transactions: List[Transaction] = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    transactions.append(Transaction(
                        date=row["Date"],
                        merchant=row.get("Merchant", ""),
                        category=row.get("Category", ""),
                        account=row["Account"],
                        original_statement=row.get("Original Statement", ""),
                        notes=row.get("Notes", ""),
                        amount=float(row["Amount"]),
                    ))
                except (KeyError, ValueError) as e:
                    # Skip malformed rows
                    continue
    except FileNotFoundError:
        pass  # File doesn't exist yet, that's fine
    return transactions


def write_transactions_csv(
    transactions: List[Transaction],
    filename: str,
) -> None:
    """
    Writes a Monarch-compatible transactions CSV.
    
    Format: Date, Merchant, Category, Account, Original Statement, Notes, Amount
    """
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Date",
            "Merchant", 
            "Category",
            "Account",
            "Original Statement",
            "Notes",
            "Amount"
        ])

        # Sort transactions by date
        sorted_transactions = sorted(transactions, key=lambda t: t.date)
        
        for txn in sorted_transactions:
            writer.writerow([
                txn.date,
                txn.merchant,
                txn.category,
                txn.account,
                txn.original_statement,
                txn.notes,
                f"{txn.amount:.2f}",
            ])