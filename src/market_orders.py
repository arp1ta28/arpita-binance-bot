from utils import get_client
import logging

client = get_client()

def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logging.info(f"Order placed: {order}")
        return order
    except Exception as e:
        logging.error(str(e))
import logging
from utils import get_client

client = get_client()

def place_market_order(symbol, side, quantity):
    try:
        logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"Market order success: {order}")
        return order

    except Exception as e:
        logging.error(f"Market order failed: {str(e)}")
        return None


if __name__ == "__main__":
    # Example test
    place_market_order("BTCUSDT", "BUY", 0.001)
