from binance.exceptions import BinanceAPIException
from bot.client import get_binance_client
from bot.utils import format_quantity, format_price
from bot.logger import logger

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    """Places a MARKET order on Binance Futures Testnet."""
    client = get_binance_client()
    try:
        safe_qty = format_quantity(symbol, quantity)
        logger.info(f"Preparing MARKET {side.upper()} order for {safe_qty} {symbol.upper()}")

        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='MARKET',
            quantity=safe_qty
        )
        
        logger.info(f"MARKET order successful. Order ID: {response.get('orderId')} | Status: {response.get('status')}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error [Market]: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error [Market]: {e}")
        raise

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    """Places a LIMIT order on Binance Futures Testnet."""
    client = get_binance_client()
    try:
        safe_qty = format_quantity(symbol, quantity)
        safe_price = format_price(symbol, price)
        
        logger.info(f"Preparing LIMIT {side.upper()} order for {safe_qty} {symbol.upper()} at {safe_price}")

        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            timeInForce='GTC', 
            quantity=safe_qty,
            price=safe_price
        )
        
        logger.info(f"LIMIT order successful. Order ID: {response.get('orderId')} | Status: {response.get('status')}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error [Limit]: {e.message}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error [Limit]: {e}")
        raise

def place_stop_limit_order(symbol: str, side: str, quantity: float, price: float, stop_price: float) -> dict:
    """Places a STOP-LIMIT order on Binance Futures Testnet."""
    client = get_binance_client()
    try:
        safe_qty = format_quantity(symbol, quantity)
        safe_price = format_price(symbol, price)
        safe_stop = format_price(symbol, stop_price)
        
        logger.info(f"Preparing STOP-LIMIT {side.upper()} order for {safe_qty} {symbol.upper()} at {safe_price} (Trigger: {safe_stop})")

        response = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            timeInForce='GTC',
            quantity=safe_qty,
            price=safe_price,
            stopPrice=safe_stop
        )
        
        logger.info(f"STOP-LIMIT order successful. Order ID: {response.get('orderId')} | Status: {response.get('status')}")
        return response

    except Exception as e:
        logger.error(f"Error [Stop-Limit]: {e}")
        raise