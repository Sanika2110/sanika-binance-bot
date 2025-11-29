# Binance Futures Order Bot

## Setup

1. Clone this repo or unzip the archive.
2. Install dependencies: `pip install -r requirements.txt`
3. Set up your Binance API credentials (see below).

## API Setup

- Get your API key and secret from Binance Futures.
- Set them as environment variables:
  - `BINANCE_API_KEY`
  - `BINANCE_API_SECRET`

## Usage

- Market Order:
  ```bash
  python src/market_orders.py BTCUSDT BUY 0.01
  ```
- Limit Order:
  ```bash
  python src/limit_orders.py BTCUSDT BUY 0.01 40000
  ```

For advanced orders, see the `/src/advanced/` folder.

## Logging

All actions are logged to `src/bot.log`.

## Notes

- No hardcoded filenames; descriptive names used.
- See `report.pdf` for analysis and screenshots.
