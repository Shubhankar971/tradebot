import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from config import BASE_URL, API_KEY, API_SECRET
from logger import setup_logger
from utils import retry

logger = setup_logger()
class BinanceClient:
    def __init__(self):
        if not API_KEY or not API_SECRET:
            raise ValueError("API credentials not set")

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params)
        return hmac.new(API_SECRET.encode(), query_string.encode(), hashlib.sha256).hexdigest()

    def _headers(self):
        return {"X-MBX-APIKEY": API_KEY}

    @retry(max_retries=3)
    def place_order(self, symbol, side, order_type, quantity, price=None):
        url = BASE_URL + "/fapi/v1/order"

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price required for LIMIT order")
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self._sign(params)

        logger.info(f"Request: {params}")

        response = requests.post(url, headers=self._headers(), params=params, timeout=10)
        data = response.json()

        logger.info(f"Response: {data}")

        if response.status_code != 200:
            raise Exception(data)

        return data
