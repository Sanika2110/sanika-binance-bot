import os
import sys
import logging
import time
from binance.client import Client
from binance.enums import *
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    filename=os.path.join(os.path.dirname(__file__), '../bot.log'),
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

API_KEY = os.getenv('BINANCE_API_KEY')
API_SECRET = os.getenv('BINANCE_API_SECRET')

if not API_KEY or not API_SECRET:
    logging.error('Binance API credentials not found. Set BINANCE_API_KEY and BINANCE_API_SECRET.')
    print('Binance API credentials not found. Set BINANCE_API_KEY and BINANCE_API_SECRET.')
    sys.exit(1)

client = Client(API_KEY, API_SECRET, testnet=True)

def validate_symbol(symbol):
    return symbol.isalnum() and symbol.endswith('USDT')

def validate_quantity(qty):
    try:
        return float(qty) > 0
    except:
        return False

def validate_int(val):
    try:
        return int(val) > 0
    except:
        return False

def main():
    if len(sys.argv) != 6:
        print('Usage: python twap.py <SYMBOL> <BUY/SELL> <TOTAL_QUANTITY> <CHUNKS> <INTERVAL_SEC>')
        sys.exit(1)
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    total_qty = sys.argv[3]
    chunks = sys.argv[4]
    interval = sys.argv[5]

    if not validate_symbol(symbol):
        logging.error(f'Invalid symbol: {symbol}')
        print('Invalid symbol.')
        sys.exit(1)
    if side not in ['BUY', 'SELL']:
        logging.error(f'Invalid side: {side}')
        print('Invalid side. Use BUY or SELL.')
        sys.exit(1)
    if not validate_quantity(total_qty):
        logging.error(f'Invalid quantity: {total_qty}')
        print('Invalid quantity.')
        sys.exit(1)
    if not (validate_int(chunks) and validate_int(interval)):
        logging.error(f'Invalid chunks or interval: {chunks}, {interval}')
        print('Invalid chunks or interval.')
        sys.exit(1)
    try:
        chunk_qty = float(total_qty) / int(chunks)
        for i in range(int(chunks)):
            order = client.futures_create_order(
                symbol=symbol,
                side=SIDE_BUY if side == 'BUY' else SIDE_SELL,
                type=ORDER_TYPE_MARKET,
                quantity=chunk_qty
            )
            logging.info(f'TWAP chunk {i+1}/{chunks} order placed: {order}')
            print(f'Chunk {i+1}/{chunks} order placed:', order['orderId'])
            if i < int(chunks) - 1:
                time.sleep(int(interval))
    except Exception as e:
        logging.error(f'TWAP order failed: {e}')
        print('TWAP order failed:', e)

if __name__ == '__main__':
    main()
