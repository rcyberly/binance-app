import argparse
from bot.orders import execute_order
from bot.logging_config import setup_logging

logger = setup_logging()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("symbol", type=str, help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("side", type=str, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("order_type", type=str, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)", default=None)

    args = parser.parse_args()

    # ✅ Replace with your actual Testnet API credentials
    api_key = "PASTE_YOUR_TESTNET_API_KEY_HERE"
    api_secret = "PASTE_YOUR_TESTNET_API_SECRET_HERE"

    try:
        result = execute_order(
            api_key,
            api_secret,
            args.symbol,
            args.side,
            args.order_type,
            args.quantity,
            args.price,
        )
        print("✅ Order placed successfully:")
        print(result)
    except Exception as e:
        print(f"❌ Error placing order: {e}")

if __name__ == "__main__":
    main()


