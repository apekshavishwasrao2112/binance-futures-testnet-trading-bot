"""Binance Futures Testnet Trading Bot package."""

from .client import (
    BinanceAuthenticationError,
    BinanceConnectionError,
    BinanceTimeoutError,
    MissingCredentialsError,
    TradingBotError,
    get_binance_client,
)
from .orders import place_limit_order, place_market_order
from .validators import ValidationError, validate_order_inputs

__all__ = [
    "BinanceAuthenticationError",
    "BinanceConnectionError",
    "BinanceTimeoutError",
    "MissingCredentialsError",
    "TradingBotError",
    "ValidationError",
    "get_binance_client",
    "place_limit_order",
    "place_market_order",
    "validate_order_inputs",
]
