import argparse
import logging
import random


# ---------- Logger ----------
def setup_logger():
    import os
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/bot.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


# ---------- Validators ----------
def validate_input(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValueError("Symbol is required")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("LIMIT orders require valid price")


# ---------- MOCK Order ----------
def place_order(symbol, side, order_type, quantity, price=None):
    logging.info(f"Request: {symbol} {side} {order_type} {quantity} {price}")

    mock_price = price if price else round(random.uniform(60000, 75000), 2)

    response = {
        "orderId": random.randint(100000, 999999),
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": mock_price
    }

    logging.info(f"Response: {response}")
    return response


# ---------- Main ----------
def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Trading Bot (Mock Mode)")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    # (kept for compatibility, not used)
    parser.add_argument("--api_key")
    parser.add_argument("--api_secret")

    args = parser.parse_args()

    try:
        validate_input(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n--- Order Request ---")
        print(vars(args))

        response = place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n--- Order Response ---")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

        print("\n SUCCESS")

    except Exception as e:
        print(f"\n FAILED: {str(e)}")


if __name__ == "__main__":
    main()
