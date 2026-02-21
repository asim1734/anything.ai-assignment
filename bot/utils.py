import math
from bot.client import get_binance_client

def get_symbol_info(symbol: str):
    client = get_binance_client()
    exchange_info = client.futures_exchange_info()
    
    for s in exchange_info['symbols']:
        if s['symbol'] == symbol.upper():
            return s
    raise ValueError(f"Symbol {symbol} not found on Binance Futures.")

def format_quantity(symbol: str, quantity: float) -> float:
    info = get_symbol_info(symbol)
    for f in info['filters']:
        if f['filterType'] == 'LOT_SIZE':
            step_size = float(f['stepSize'])
            precision = max(0, int(round(-math.log10(step_size))))
            return round(quantity, precision)
    return quantity

def format_price(symbol: str, price: float) -> float:
    info = get_symbol_info(symbol)
    for f in info['filters']:
        if f['filterType'] == 'PRICE_FILTER':
            tick_size = float(f['tickSize'])
            precision = max(0, int(round(-math.log10(tick_size))))
            return round(price, precision)
    return price