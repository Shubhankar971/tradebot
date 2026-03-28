import argparse
from client import BinanceClient


def validate_args(args):
    if args.quantity <= 0:
        raise ValueError("Quantity must be positive")

    if args.type == "LIMIT" and args.price is None:
        raise ValueError("Price required for LIMIT orders")


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trader")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
args = parser.parse_args()

    try:
        validate_args(args)

        client = BinanceClient()

        print("\n=== Order Request === - cli.py:28")
        print(vars(args))

        res = client.place_order(args.symbol, args.side, args.type, args.quantity, args.price)

        print("\n=== Order Response === - cli.py:33")
        print(f"Order ID: {res.get('orderId')} - cli.py:34")
        print(f"Status: {res.get('status')} - cli.py:35")
        print(f"Executed Qty: {res.get('executedQty')} - cli.py:36")
        print(f"Avg Price: {res.get('avgPrice', 'N/A')} - cli.py:37")
        print("\n✅ Success - cli.py:38")
    except Exception as e:
       print(f"\n❌ Error: {e} - cli.py:40")


    if __name__ == "__main__":
      main()
