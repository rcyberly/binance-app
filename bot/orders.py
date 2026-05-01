import logging
from bot.client import BinanceFuturesClient
from bot.validators import validate_order

logger = logging.getLogger(__name__)

def execute_order(api_key, api_secret, symbol, side, order_type, quantity, price=None):
    validate_order(symbol, side, order_type, quantity, price)

    client = BinanceFuturesClient(api_key, api_secret)
    try:
        response = client.place_order(symbol, side, order_type, quantity, price)
        logger.info(f"Order response: {response}")
        # ✅ Return full Binance API response directly
        return response
    except Exception as e:
        logger.error(f"Order failed: {e}")
        raise
