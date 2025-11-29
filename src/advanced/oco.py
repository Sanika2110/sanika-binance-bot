import os
import sys
import logging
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

def validate_price(price):
    try:
        return float(price) > 0
    except:
        return False

def main():
    if len(sys.argv) != 7:
        print('Usage: python oco.py <SYMBOL> <BUY/SELL> <QUANTITY> <TAKE_PROFIT_PRICE> <STOP_PRICE> <STOP_LIMIT_PRICE>')
        sys.exit(1)
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    qty = sys.argv[3]
    take_profit = sys.argv[4]
    stop_price = sys.argv[5]
    stop_limit = sys.argv[6]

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
    if not (validate_price(take_profit) and validate_price(stop_price) and validate_price(stop_limit)):
        logging.error(f'Invalid prices: {take_profit}, {stop_price}, {stop_limit}')
        print('Invalid prices.')
        sys.exit(1)
    try:
        tp_order = client.futures_create_order(
            symbol=symbol,
            side=SIDE_SELL if side == 'BUY' else SIDE_BUY,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=qty,
            price=take_profit
        )
        sl_order = client.futures_create_order(
            symbol=symbol,
            side=SIDE_SELL if side == 'BUY' else SIDE_BUY,
            type=ORDER_TYPE_STOP,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=qty,
            price=stop_limit,
            stopPrice=stop_price
        )
        logging.info(f'OCO orders placed: TP {tp_order}, SL {sl_order}')
        print('OCO orders placed:', 'TP:', tp_order['orderId'], 'SL:', sl_order['orderId'])
    except Exception as e:
        logging.error(f'OCO order failed: {e}')
        print('OCO order failed:', e)

if __name__ == '__main__':
    main()
