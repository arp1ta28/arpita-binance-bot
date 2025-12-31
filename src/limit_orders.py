import logging
from utils import get_client

client = get_client()

def place_limit_order(symbol, side, quantity, price):
    try:
        logging.info(
            f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"Limit order placed: {order}")
        return order

    except Exception as e:
        logging.error(f"Limit order failed: {str(e)}")
        return None


if __name__ == "__main__":
    place_limit_order("BTCUSDT", "SELL", 0.001, 90000)