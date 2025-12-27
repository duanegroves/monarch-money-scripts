import json
from monarch_common.csv_writer import write_balance_history_csv
from monarch_common.models import BalanceHistory

from .config import get_account_name, get_input_file, get_output_file

def create_balance_history(account_name: str, data: dict) -> BalanceHistory:
    """
    Create a BalanceHistory object by summing all iAmt values per day.

    Args:
        account_name (str): Name of the account.
        data (dict): JSON-like dictionary containing fundData.

    Returns:
        BalanceHistory: Object containing balances by date.
    """
    balances = {}
    for date, funds in data.get("fundData", {}).items():
        total_iAmt = sum(fund.get("iAmt", 0) for fund in funds)
        balances[date] = total_iAmt
    return BalanceHistory(account_name=account_name, balances_by_date=balances)

# Example usage
def main() -> None:
    # Load your JSON data
    with open(get_input_file()) as f:
        json_data = json.load(f)

    history = create_balance_history(get_account_name(), json_data)

    write_balance_history_csv(
        account_name=get_account_name(),
        balances_by_date=history.balances_by_date,
        filename=get_output_file(),
    )

if __name__ == "__main__":
    main()
