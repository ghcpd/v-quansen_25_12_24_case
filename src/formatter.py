"""Simple currency formatting."""
from decimal import Decimal

CURRENCY_SYMBOL = "$"


def to_currency(value: Decimal) -> str:
    return f"{CURRENCY_SYMBOL}{value:.2f}"
