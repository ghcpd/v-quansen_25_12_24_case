"""Pricing helpers for invoice calculations."""
from decimal import Decimal, ROUND_HALF_UP
from typing import Iterable, Mapping

CURRENCY_QUANTIZE = Decimal("0.01")
EXPRESS_SURCHARGE = Decimal("15.00")


def _to_decimal(value: float | int | str | Decimal) -> Decimal:
    """Normalize incoming values to a two-decimal Decimal."""
    if isinstance(value, Decimal):
        return value.quantize(CURRENCY_QUANTIZE)
    return Decimal(str(value)).quantize(CURRENCY_QUANTIZE)


def apply_discounts(subtotal: float | int | str | Decimal, discounts: Iterable[Mapping[str, float | int | str]]) -> Decimal:
    """Apply a sequence of discounts (percent or fixed) to a subtotal."""
    total = _to_decimal(subtotal)
    for discount in discounts:
        dtype = discount.get("type", "percent")
        raw_value = _to_decimal(discount.get("value", 0))
        if dtype == "percent":
            total -= (total * raw_value / Decimal("100"))
        elif dtype == "fixed":
            total -= raw_value
        else:
            raise ValueError(f"Unsupported discount type: {dtype}")
    return total


def apply_tax(amount: float | int | str | Decimal, tax_rate_percent: float | int | str | Decimal) -> Decimal:
    amount_dec = _to_decimal(amount)
    rate_dec = _to_decimal(tax_rate_percent)
    taxed = amount_dec + (amount_dec * rate_dec / Decimal("100"))
    return taxed.quantize(CURRENCY_QUANTIZE, rounding=ROUND_HALF_UP)


def apply_shipping_surcharge(amount: float | int | str | Decimal, shipping_option: str) -> Decimal:
    base = _to_decimal(amount)
    if shipping_option.lower() == "express":
        return (base + EXPRESS_SURCHARGE).quantize(CURRENCY_QUANTIZE, rounding=ROUND_HALF_UP)
    return base
