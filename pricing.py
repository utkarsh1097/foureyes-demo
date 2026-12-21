"""Minimal pricing utilities for foureyes E2E demo."""

from __future__ import annotations

import math


def apply_tax(subtotal: float, tax_rate_pct: float) -> float:
    if not math.isfinite(subtotal) or subtotal < 0:
        raise ValueError("subtotal must be a finite non-negative number")
    if not (0.0 <= tax_rate_pct <= 100.0):
        raise ValueError("tax_rate_pct must be between 0 and 100")
    return round(subtotal * (1.0 + tax_rate_pct / 100.0), 2)


def apply_discount(price: float, discount_pct: float) -> float:
    if not math.isfinite(price) or price < 0:
        raise ValueError("price must be a finite non-negative number")
    if not (0.0 <= discount_pct <= 100.0):
        raise ValueError("discount_pct must be between 0 and 100")
    return round(price * (1.0 - discount_pct / 100.0), 2)


def calculate_order_total(
    item_prices: list[float],
    discount_pct: float = 0.0,
    tax_rate_pct: float = 0.0,
) -> float:
    """Return the order total: sum the items, apply the discount, then the tax.

    Rounding is sequential: the discounted subtotal is rounded to 2 decimals
    before tax is applied, and the taxed total is rounded again. This can
    differ by 0.01 from rounding only once at the end.
    """
    for price in item_prices:
        if not math.isfinite(price) or price < 0:
            raise ValueError("each item price must be a finite non-negative number")
    subtotal = sum(item_prices)
    discounted = apply_discount(subtotal, discount_pct)
    return apply_tax(discounted, tax_rate_pct)
