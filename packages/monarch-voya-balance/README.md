# Monarch Voya Balance - 401k Balance Scraper

Extract daily balance history from Voya 401k accounts for import into Monarch Money.

## Setup

1. **Install dependencies:**
   ```sh
   uv sync
   ```

2. **Configure environment variables:**
   ```sh
   cp example.env .env
   ```
   Edit the `.env` file with your Voya credentials (see the example.env file for detailed instructions).

   **Security Warning:** Cookie-based authentication is fragile and may break frequently.

3. **Run the scraper:**
   ```sh
   uv run python -m monarch_voya_balance
   ```

## Output

Generates `../data/output/balances.csv` containing daily balance history for Monarch Money import.

## Data Collection

The scraper fetches daily closing balances by:
- Making API requests for each day individually
- Querying balances from 2 years ago until yesterday
- Handling rate limiting and session timeouts automatically

Each balance entry includes the date and closing value for that day.

## Troubleshooting

- **Session expired**: Refresh cookies in `.env` file
- **Rate limiting**: Increase `REQUEST_DELAY_SECONDS`
- **Missing data**: Check PLAN_ID is correct

The scraper fetches balances from 2 years ago until yesterday, making ~730 API requests.
