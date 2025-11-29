import os
import sys
import logging
from binance.client import Client
from binance.enums import *
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    filename=os.path.join(os.path.dirname(__file__), 'bot.log'),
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

def validate_price(price):
    try:
        return float(price) > 0
    except:
        return False

def main():
    if len(sys.argv) != 5:
        print('Usage: python limit_orders.py <SYMBOL> <BUY/SELL> <QUANTITY> <PRICE>')
        sys.exit(1)
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    qty = sys.argv[3]
    price = sys.argv[4]

    if not validate_symbol(symbol):
        logging.error(f'Invalid symbol: {symbol}')
        print('Invalid symbol.')
        sys.exit(1)
    if side not in ['BUY', 'SELL']:
        logging.error(f'Invalid side: {side}')
        print('Invalid side. Use BUY or SELL.')
        sys.exit(1)
    if not validate_quantity(qty):
        logging.error(f'Invalid quantity: {qty}')
        print('Invalid quantity.')
        sys.exit(1)
    if not validate_price(price):
        logging.error(f'Invalid price: {price}')
        print('Invalid price.')
        sys.exit(1)
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=SIDE_BUY if side == 'BUY' else SIDE_SELL,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=qty,
            price=price
        )
        logging.info(f'Limit order placed: {order}')
        print('Order placed:', order['orderId'])
    except Exception as e:
        logging.error(f'Order failed: {e}')
        print('Order failed:', e)

if __name__ == '__main__':
    main()
