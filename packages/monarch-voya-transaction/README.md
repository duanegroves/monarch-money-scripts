# Monarch Voya Transaction - Transaction Processor

Process Voya transaction exports into Monarch Money compatible CSV format.

## Setup

1. **Install dependencies:**
   ```sh
   uv sync
   ```

2. **Configure environment variables:**
   ```sh
   cp example.env .env
   ```
   Edit the `.env` file with your transaction file paths (see the example.env file for details).

3. **Prepare your data:**
   Export transaction data from Voya and place the JSON files at the paths specified in your `.env` file.

4. **Run the processor:**
   ```sh
   uv run python -m monarch_voya_transaction
   ```

## Output

Generates `../data/output/transactions.csv` containing formatted transactions for Monarch Money import.

## Data Processing

The processor:
- Reads all specified transaction JSON files
- Maps Voya transaction types to Monarch Money categories
- Extracts transaction details (date, amount, description, etc.)
- Outputs in Monarch Money transaction CSV format

## Transaction Categories

- **Contributions** → Paychecks (Roth) or Other Income
- **Fees** → Financial Fees
- **Cash Earnings** → Interest
