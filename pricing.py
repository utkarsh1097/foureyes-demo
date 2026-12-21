"""Minimal pricing utilities for foureyes E2E demo."""

from __future__ import annotations


def apply_tax(subtotal: float, tax_rate_pct: float) -> float:
    if subtotal < 0:
        raise ValueError("subtotal must be non-negative")
    if not (0.0 <= tax_rate_pct <= 100.0):
        raise ValueError("tax_rate_pct must be between 0 and 100")
    return round(subtotal * (1.0 + tax_rate_pct / 100.0), 2)


def apply_discount(price: float, discount_pct: float) -> float:
    if price < 0:
        raise ValueError("price must be non-negative")
    if not (0.0 <= discount_pct <= 100.0):
        raise ValueError("discount_pct must be between 0 and 100")
    return round(price * (1.0 - discount_pct / 100.0), 2)


def calculate_order_total(
    item_prices: list[float],
    discount_pct: float = 0.0,
    tax_rate_pct: float = 0.0,
) -> float:
    subtotal = sum(item_prices)
    discounted = apply_discount(subtotal, discount_pct)
    return apply_tax(discounted, tax_rate_pct)
