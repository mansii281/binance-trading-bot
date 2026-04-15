import logging
import random

def place_order(client, symbol, side, order_type, quantity, price=None):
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