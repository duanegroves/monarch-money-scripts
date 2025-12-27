# Monarch Aptia465 Invest Balance - Balance History Processor

Process Aptia465 invest balance history exports into Monarch Money compatible CSV format.

## Setup

1. **Install dependencies:**
   ```sh
   uv sync
   ```

2. **Configure environment variables:**
   ```sh
   cp example.env .env
   ```
   Edit the `.env` file with your balance history file path (see the example.env file for details).

3. **Prepare your data:**
   Export your balance history from Aptia465 invest and place the JSON file at the path specified in your `.env` file.

4. **Run the processor:**
   ```sh
   uv run python -m monarch_aptia465_invest_balance
   ```

## Output

Generates `../data/output/balance_history.csv` containing formatted balance history for Monarch Money import.

## Data Format

The input JSON should contain a `fundData` object with date keys and fund arrays:
```json
{
  "fundData": {
    "2024-01-01": [{"iAmt": 1000.50}, {"iAmt": 500.25}],
    "2024-01-02": [{"iAmt": 1005.75}, {"iAmt": 502.30}]
  }
}
```

The processor sums all `iAmt` values for each date to create balance entries.

## Troubleshooting

- **File not found**: Check that the JSON file path in your `.env` matches the actual file location
- **Invalid JSON**: Verify your Aptia465 invest export is valid JSON with the expected `fundData` structure
- **Empty output**: Ensure the JSON contains balance data in the expected format
