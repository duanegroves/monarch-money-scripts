# Monarch Aptia465 Invest Transaction - Transaction Processor

Process Aptia465 invest transaction exports into Monarch Money compatible CSV format.

## Setup

1. **Install dependencies:**
   ```sh
   uv sync
   ```

2. **Configure environment variables:**
   ```sh
   cp example.env .env
   ```
   Edit the `.env` file with your transaction file path (see the example.env file for details).

3. **Prepare your data:**
   Export your transactions from Aptia465 invest and place the JSON file at the path specified in your `.env` file.

4. **Run the processor:**
   ```sh
   uv run python -m monarch_aptia465_invest_transaction
   ```

## Output

Generates `../data/output/transactions.csv` containing formatted transactions for Monarch Money import.

## Data Format

The input JSON should contain transaction data in the expected format. The processor will parse and format transactions for Monarch Money compatibility.

## Troubleshooting

- **File not found**: Check that the JSON file path in your `.env` matches the actual file location
- **Invalid JSON**: Verify your Aptia465 invest export is valid JSON with the expected transaction structure
- **Empty output**: Ensure the JSON contains transaction data in the expected format
