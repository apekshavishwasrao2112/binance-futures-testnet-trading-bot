"""Command line interface for the Binance Futures trading bot."""

from __future__ import annotations

import argparse
import sys

from bot.orders import place_limit_order, place_market_order
from bot.logging_config import logger


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(description="Place market or limit orders on Binance Futures testnet")
    parser.add_argument("--symbol", required=True, help="Trading symbol, for example BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Required for LIMIT orders")
    return parser


def print_summary(args: argparse.Namespace) -> None:
    """Print a polished order summary before the request is sent."""
    print("\n" + "=" * 36)
    print("ORDER REQUEST")
    print("=" * 36)
    print(f"Symbol: {args.symbol.upper()}")
    print(f"Side: {args.side}")
    print(f"Order Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.price is not None:
        print(f"Price: {args.price}")
    print("=" * 36)


def print_result(result: dict[str, object]) -> None:
    """Print the formatted Binance order response."""
    print("\n" + "=" * 36)
    print("ORDER RESPONSE")
    print("=" * 36)
    print(f"Order ID: {result['order_id']}")
    print(f"Status: {result['status']}")
    print(f"Executed Quantity: {result['executed_quantity']}")
    print(f"Average Price: {result['average_price']}")
    print("Success: Order placed successfully.")
    print("=" * 36)


def main() -> int:
    """Run the CLI entrypoint."""
   
    parser = build_parser()
    args = parser.parse_args()
    print_summary(args)

    try:
        if args.type == "MARKET":
            result = place_market_order(args.symbol, args.side, args.quantity)
        else:
            result = place_limit_order(args.symbol, args.side, args.quantity, args.price)
        print_result(result)
        logger.info("CLI | Order completed successfully for %s", args.symbol)
        return 0
    except Exception as exc:  
        print(f"\nError: {exc}")
        logger.exception("CLI | Order failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
