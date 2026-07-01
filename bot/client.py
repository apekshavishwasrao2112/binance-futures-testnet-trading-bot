"""Reusable Binance Futures client wrapper."""

from __future__ import annotations

import os
from typing import Any

from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import RequestException, Timeout

from .config import load_environment
from .logging_config import logger


class TradingBotError(Exception):
    """Base exception for this trading bot."""


class MissingCredentialsError(TradingBotError):
    """Raised when API credentials are missing."""


class BinanceConnectionError(TradingBotError):
    """Raised when the Binance connection fails."""


class BinanceAuthenticationError(TradingBotError):
    """Raised when Binance rejects the API credentials."""


class BinanceTimeoutError(TradingBotError):
    """Raised when the Binance request times out."""


def get_binance_client() -> Any:
    """Return an authenticated Binance Futures client."""
   
    load_environment()

    api_key = os.getenv("BINANCE_API_KEY", "").strip()
    secret_key = os.getenv("BINANCE_SECRET_KEY", "").strip()

    if not api_key or not secret_key:
        raise MissingCredentialsError(
            "Missing Binance credentials. Please add BINANCE_API_KEY and BINANCE_SECRET_KEY to the .env file."
        )

    try:
        from binance.client import Client
    except ImportError as exc:
        raise TradingBotError(
            "The python-binance futures client could not be imported. Please install the project requirements."
        ) from exc

    try:
        client = Client(api_key=api_key, api_secret=secret_key, testnet=True)
        logger.info("API request | Initializing Binance Futures client")
        client.futures_account() 
        logger.info("API response | Binance client authentication succeeded")
        return client
    except BinanceAPIException as exc:
        message = str(exc).lower()
        if "invalid api key" in message or exc.code in {401, -2015}:
            raise BinanceAuthenticationError(
                "Invalid Binance API key or secret. Please verify the credentials in the .env file."
            ) from exc
        if exc.code in {403, 401}:
            raise BinanceAuthenticationError(
                "Binance rejected the authentication attempt. Please confirm your API key permissions."
            ) from exc
        raise TradingBotError(f"Binance API error: {exc}") from exc
    except Timeout as exc:
        logger.exception("Network timeout while connecting to Binance")
        raise BinanceTimeoutError("Request timed out while contacting Binance. Please try again.") from exc
    except (RequestException, BinanceRequestException) as exc:
        logger.exception("Network failure while connecting to Binance")
        raise BinanceConnectionError("Network failure while connecting to Binance. Please check your internet connection.") from exc
    except Exception as exc: 
        logger.exception("Unexpected error while creating Binance client")
        raise TradingBotError(f"Unexpected error while creating the Binance client: {exc}") from exc
