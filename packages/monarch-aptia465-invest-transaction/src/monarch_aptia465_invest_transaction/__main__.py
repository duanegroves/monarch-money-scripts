"""CLI entry point for Aptia465 invest transaction processor."""

import csv
from monarch_common.csv_writer import write_transactions_csv
from monarch_common.models import Transaction, Category

from .config import get_account_name, get_input_file, get_output_file


# Transaction type constants
BUY_INVESTMENTS = "BUY INVESTMENTS"
PURCHASE_FUND_TRANSFER = "PURCHASE DUE TO FUND TRANSFER"
SALE_FUND_TRANSFER = "SALE DUE TO FUND TRANSFER"
REINVESTED_DIVIDEND = "REINVESTED DIVIDEND"

# Category mappings
CATEGORY_MAP = {
    BUY_INVESTMENTS: Category.BUY.value,
    PURCHASE_FUND_TRANSFER: Category.BUY.value,
    SALE_FUND_TRANSFER: Category.SELL.value,
    REINVESTED_DIVIDEND: Category.DIVIDENDS_CAPITAL_GAINS.value,
}

# Transaction types that represent outflows (negative amounts)
OUTFLOW_TYPES = {BUY_INVESTMENTS, PURCHASE_FUND_TRANSFER}


def map_transaction(row: dict) -> list[Transaction]:
    """Transforms a CSV row into one or more Transaction objects."""
    tx_type = row.get("Type", "")
    amount = float(row.get("Amount", 0) or 0)
    date = row.get("Date", "")
    fund = row.get("Fund", "")
    account = get_account_name()
    units = row.get("Units", "")
    price = row.get("Price", "")

    if tx_type == REINVESTED_DIVIDEND:
        # Split reinvested dividends into income + purchase transactions
        dividend_amount = abs(amount)

        return [
            Transaction(
                date=date,
                merchant=fund,
                category=Category.DIVIDENDS_CAPITAL_GAINS.value,
                account=account,
                original_statement=f"{fund} - Dividend Reinvestment - {units} units @ ${price}",
                notes="",
                amount=dividend_amount
            ),
            Transaction(
                date=date,
                merchant=fund,
                category=Category.BUY.value,
                account=account,
                original_statement=f"{fund} - Reinvested Dividend Purchase - {units} units @ ${price}",
                notes="",
                amount=-dividend_amount
            )
        ]

    # Handle regular transaction types
    final_amount = -abs(amount) if tx_type in OUTFLOW_TYPES else abs(amount)

    return [
        Transaction(
            date=date,
            merchant=fund,
            category=CATEGORY_MAP.get(tx_type, Category.UNCATEGORIZED.value),
            account=account,
            original_statement=f"{fund} - {units} units @ ${price} - {tx_type}",
            notes="",
            amount=final_amount
        )
    ]


def create_transactions(csv_file: str) -> list[Transaction]:
    """Parse transactions from Aptia465 invest CSV file."""
    transactions = []
    with open(csv_file, 'r', newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if row.get("Date"):  # Skip empty rows
                transactions.extend(map_transaction(row))
    return transactions


def main() -> None:
    """Main entry point for the Aptia465 invest transaction processor."""
    transactions = create_transactions(get_input_file())

    if transactions:
        write_transactions_csv(transactions, get_output_file())
        print(f"✅ Wrote {len(transactions)} transactions to {get_output_file()}")
    else:
        print("❌ No transactions found to process")


if __name__ == "__main__":
    main()
