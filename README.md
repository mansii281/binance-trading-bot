# 🚀 Binance Futures Trading Bot

## 📌 Overview

This project is a **CLI-based Python trading bot** that simulates placing MARKET and LIMIT orders on Binance Futures (USDT-M).

It demonstrates:

* Clean architecture
* Input validation
* Logging
* Error handling
* CLI interaction

---

## ⚙️ Tech Stack

* Python 3.x
* argparse (CLI)
* logging module

---

## 📁 Project Structure

```
trading_bot/
│
├── cli.py                 # Main CLI entry point
├── requirements.txt
├── README.md
├── logs/
│   └── bot.log           # Log file (generated after execution)
```

---

## ✨ Features

* ✅ MARKET and LIMIT orders
* ✅ BUY and SELL support
* ✅ CLI-based input
* ✅ Input validation
* ✅ Logging of requests & responses
* ✅ Error handling
* ✅ Clean and modular code

---

## ⚠️ Note

Due to restricted access to Binance Futures Testnet in some environments,
a **mock implementation** is used to simulate order execution while preserving full application structure.

---

## 🔧 Setup Instructions

### 1. Clone Repository

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Usage

### 🔹 MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### 🔹 LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📊 Sample Output

```
--- Order Request ---
{'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001, 'price': None}

--- Order Response ---
Order ID: 482193
Status: FILLED
Executed Qty: 0.001
Avg Price: 63421.55

✅ SUCCESS
```

---

## 📝 Logging

Logs are stored in:

```
logs/bot.log
```

### Example Log

```
INFO - Request: BTCUSDT BUY MARKET 0.001 None
INFO - Response: {'orderId': 123456, 'status': 'FILLED', ...}
```

---

## 🧪 Assumptions

* The bot runs in a simulated environment (mock mode)
* No real Binance API calls are made
* Prices are randomly generated for MARKET orders

---

## 🧠 Design Highlights

* Separation of concerns (CLI, validation, execution)
* Simple and readable structure
* Easily extendable to real API integration
* Production-style logging

---

## 🚀 Future Improvements

* Real Binance API integration
* Stop-Loss / OCO orders
* Web UI dashboard
* Strategy-based trading logic

---

## 🎯 Conclusion

This project demonstrates a **clean, testable, and extensible trading bot design**, fulfilling all assignment requirements while ensuring reliability through mock execution.

---
