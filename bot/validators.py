"""Validation helpers for trading inputs."""

from __future__ import annotations

from typing import Any


class ValidationError(ValueError):
    """Raised when a trading input is invalid."""


def validate_symbol(symbol: Any) -> str:
    """Ensure the symbol is a non-empty string and normalize it."""
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValidationError("Symbol is required. Example: BTCUSDT")
    return symbol.strip().upper()


def validate_side(side: Any) -> str:
    """Ensure the side is BUY or SELL."""
    if not isinstance(side, str):
        raise ValidationError("Side must be BUY or SELL.")

    normalized_side = side.strip().upper()
    if normalized_side not in {"BUY", "SELL"}:
        raise ValidationError("Side must be BUY or SELL.")
    return normalized_side


def validate_order_type(order_type: Any) -> str:
    """Ensure the order type is MARKET or LIMIT."""
    if not isinstance(order_type, str):
        raise ValidationError("Order type must be MARKET or LIMIT.")

    normalized_type = order_type.strip().upper()
    if normalized_type not in {"MARKET", "LIMIT"}:
        raise ValidationError("Order type must be MARKET or LIMIT.")
    return normalized_type


def validate_quantity(quantity: Any) -> float:
    """Ensure the quantity is a positive number."""
    try:
        numeric_quantity = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Quantity must be a positive number.") from exc

    if numeric_quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")
    return numeric_quantity


def validate_price(price: Any, order_type: str) -> float | None:
    """Validate the price for LIMIT orders."""
    if order_type != "LIMIT":
        return None

    if price is None:
        raise ValidationError("Price is required for LIMIT orders.")

    try:
        numeric_price = float(price)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Price must be a positive number.") from exc

    if numeric_price <= 0:
        raise ValidationError("Price must be greater than zero.")
    return numeric_price


def validate_order_inputs(
    symbol: Any,
    side: Any,
    order_type: Any,
    quantity: Any,
    price: Any = None,
) -> dict[str, Any]:
    """Validate the full order request and return normalized values."""
  
    return {
        "symbol": validate_symbol(symbol),
        "side": validate_side(side),
        "order_type": validate_order_type(order_type),
        "quantity": validate_quantity(quantity),
        "price": validate_price(price, validate_order_type(order_type)),
    }
