import logging
import os
from binance.client import Client
from config import API_KEY, API_SECRET, USE_TESTNET

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_client():
    client = Client(API_KEY, API_SECRET)

    if USE_TESTNET:
        client.FUTURES_URL = "https://testnet.binancefuture.com"

    return client