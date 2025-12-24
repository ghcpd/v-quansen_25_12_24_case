"""Shared money helpers."""
from decimal import Decimal, ROUND_HALF_UP

CURRENCY_QUANTIZE = Decimal("0.01")


def to_decimal(value: float | int | str | Decimal) -> Decimal:
    """Normalize incoming values to a two-decimal Decimal."""
    if isinstance(value, Decimal):
        return value.quantize(CURRENCY_QUANTIZE)
    return Decimal(str(value)).quantize(CURRENCY_QUANTIZE)


def quantize_currency(value: Decimal) -> Decimal:
    return value.quantize(CURRENCY_QUANTIZE, rounding=ROUND_HALF_UP)
