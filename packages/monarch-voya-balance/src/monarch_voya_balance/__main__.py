"""CLI entry point for Voya scraper."""

from monarch_common.csv_writer import write_balance_history_csv

from .config import MIN_DATE, START_DATE, get_account_name, get_csv_file
from .scraper import fetch_daily_balances


def main() -> None:
    """Main entry point for the Voya scraper."""
    print("=" * 60)
    print("Monarch Voya Balance - Balance History Scraper")
    print("=" * 60)
    print()
    print(f"Account: {get_account_name()}")
    print(f"Output: {get_csv_file()}")
    print(f"Date range: {MIN_DATE} to {START_DATE}")
    print()

    # Fetch balances
    balances = fetch_daily_balances(
        start_date=START_DATE,
        min_date=MIN_DATE,
    )

    if not balances:
        print()
        print("❌ No balances were fetched. Please check your configuration:")
        print("   - PLAN_ID is correct")
        print("   - COOKIE_HEADER is fresh and valid")
        print("   - You're connected to the internet")
        return

    # Write to CSV
    write_balance_history_csv(
        account_name=get_account_name(),
        balances_by_date=balances,
        filename=get_csv_file(),
    )

    print()
    print("=" * 60)
    print(f"✅ Success! Wrote {len(balances)} balances to {get_csv_file()}")
    print("=" * 60)
    print()
    print("Next steps:")
    print("1. Open Monarch Money")
    print("2. Go to Settings → Accounts")
    print("3. Find your account and click 'Import CSV'")
    print("4. Upload the generated CSV file")


if __name__ == "__main__":
    main()
