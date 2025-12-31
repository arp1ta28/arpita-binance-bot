print("config loaded")
from binance.client import Client
import os
API_KEY = "PUT_YOUR_TESTNET_API_KEY_HERE"
API_SECRET = "PUT_YOUR_TESTNET_API_SECRET_HERE"

client = Client(API_KEY, API_SECRET)

client.FUTURES_URL = "https://testnet.binancefuture.com"
API_KEY = "test_key"
API_SECRET = "test_secret"

BASE_URL = "https://testnet.binancefuture.com"
USE_TESTNET = True
