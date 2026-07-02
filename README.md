# Binance Futures Testnet Trading Bot

This project is a Python CLI application that places MARKET and LIMIT orders on the Binance USDT-M Futures Testnet using the python-binance library. It is designed as a beginner-friendly internship assignment that demonstrates clean Python code, environment-based configuration, input validation, exception handling, and structured logging.

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI-based input
- Input validation
- Exception handling
- Structured logging
- Environment variable support using `.env`
- Modular project architecture

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── config.py
├── logs/
├── .env
├── .env.example
├── cli.py
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.x
- Binance Futures Testnet account
- Testnet API Key and Secret
- Internet connection

## Configuration

Create a `.env` file in the project root and add your Binance Futures Testnet credentials:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
```

> Do not commit your `.env` file to GitHub. Only commit `.env.example`.

## Usage

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 58250
```

## Sample Output

The application prints a clear summary of the order request and response, including:

- Order Request
- Order Response
- Order ID
- Status
- Executed Quantity
- Average Price
- Success/Failure message

## Logging

Every API request, response, and error is written to `bot.log` in the `logs` folder for troubleshooting and review.

## Assumptions

- Uses Binance Futures Testnet only.
- No real funds are used.
- Valid Testnet API credentials are required.
- Internet connection is required.

## Technologies Used

- Python 3
- python-binance
- python-dotenv
- requests
- argparse
- logging

## Future Improvements

Possible enhancements for this project include:

- Stop-Limit orders
- OCO orders
- Interactive CLI
- Web UI
- Unit tests

## Author

**Apeksha Vishwasrao**

**Apeksha Vishwasrao**

Python Full Stack Developer | Computer Engineering Graduate (2026)

This project was developed as part of the Python Developer internship assessment for Primetrade.ai. It demonstrates the use of the Binance Futures Testnet API, modular Python architecture, input validation, structured logging, and exception handling.

GitHub: https://github.com/apekshavishwasrao2112

LinkedIn: https://www.linkedin.com/in/apeksha-vishwasrao-10a5a1343/