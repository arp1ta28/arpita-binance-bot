import sys
import os
import time
import logging

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_client

client = get_client()

def place_twap_order(symbol, side, total_quantity, slices, interval_seconds):
    try:
        slice_qty = total_quantity / slices
        logging.info(
            f"Starting TWAP: {symbol} {side} total={total_quantity}, slices={slices}"
        )

        for i in range(slices):
            logging.info(
                f"TWAP slice {i+1}/{slices}: {symbol} {side} {slice_qty}"
            )

            client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=slice_qty
            )

            time.sleep(interval_seconds)

        logging.info("TWAP order completed")

    except Exception as e:
        logging.error(f"TWAP order failed: {str(e)}")


if __name__ == "__main__":
    place_twap_order("BTCUSDT", "BUY", 0.005, 5, 5)