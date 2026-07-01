"""Reusable order placement helpers for Binance Futures."""

from __future__ import annotations

from typing import Any

from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import RequestException, Timeout

from .client import (
    BinanceAuthenticationError,
    BinanceConnectionError,
    BinanceTimeoutError,
    TradingBotError,
    get_binance_client,
)
from .logging_config import logger
from .validators import ValidationError, validate_order_inputs


def _format_order_response(response: dict[str, Any]) -> dict[str, Any]:
    """Normalize the Binance response into a beginner-friendly structure."""
    return {
        "order_id": response.get("orderId") or response.get("id") or "N/A",
        "status": response.get("status") or "UNKNOWN",
        "executed_quantity": response.get("executedQty") or response.get("cumQty") or 0,
        "average_price": response.get("avgPrice") or response.get("price") or 0,
        "raw_response": response,
    }


def place_market_order(symbol: str, side: str, quantity: float) -> dict[str, Any]:
    """Place a market order on Binance Futures Testnet."""
   
    try:
        normalized = validate_order_inputs(symbol, side, "MARKET", quantity)
        client = get_binance_client()
        logger.info("API request | placing market order | symbol=%s side=%s quantity=%s", normalized["symbol"], normalized["side"], normalized["quantity"])
        response = client.futures_create_order(
            symbol=normalized["symbol"],
            side=normalized["side"],
            type="MARKET",
            quantity=normalized["quantity"],
        
        )
        logger.info("API response | market order response=%s", response)
        return _format_order_response(response)
    except ValidationError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceAuthenticationError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceTimeoutError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceConnectionError as exc:
        raise TradingBotError(str(exc)) from exc
    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.exception("Binance API error while placing market order")
        raise TradingBotError(f"Binance rejected the order request: {exc}") from exc
    except (RequestException, Timeout) as exc:
        logger.exception("Network failure while placing market order")
        raise TradingBotError("Network failure while placing the order. Please check your connection.") from exc
    except Exception as exc: 
        logger.exception("Unexpected exception while placing market order")
        raise TradingBotError(f"Unexpected error while placing the order: {exc}") from exc


def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict[str, Any]:
    """Place a limit order on Binance Futures Testnet."""
    try:
        normalized = validate_order_inputs(symbol, side, "LIMIT", quantity, price)
        client = get_binance_client()
        logger.info("API request | placing limit order | symbol=%s side=%s quantity=%s price=%s", normalized["symbol"], normalized["side"], normalized["quantity"], normalized["price"])
        response = client.futures_create_order(
            symbol=normalized["symbol"],
            side=normalized["side"],
            type="LIMIT",
            quantity=normalized["quantity"],
            price=normalized["price"],
            timeInForce="GTC",
        )
        logger.info("API response | limit order response=%s", response)
        return _format_order_response(response)
    except ValidationError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceAuthenticationError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceTimeoutError as exc:
        raise TradingBotError(str(exc)) from exc
    except BinanceConnectionError as exc:
        raise TradingBotError(str(exc)) from exc
    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.exception("Binance API error while placing limit order")
        raise TradingBotError(f"Binance rejected the order request: {exc}") from exc
    except (RequestException, Timeout) as exc:
        logger.exception("Network failure while placing limit order")
        raise TradingBotError("Network failure while placing the order. Please check your connection.") from exc
    except Exception as exc: 
        logger.exception("Unexpected exception while placing limit order")
        raise TradingBotError(f"Unexpected error while placing the order: {exc}") from exc
