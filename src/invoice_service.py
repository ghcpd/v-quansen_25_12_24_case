"""Invoice orchestration that ties pricing helpers together.

The current implementation contains intentional defects for demonstration/testing.
"""
from decimal import Decimal
from typing import Iterable, Mapping

from src import formatter, pricing


def calculate_total(
    subtotal: float | int | str | Decimal,
    discounts: Iterable[Mapping[str, float | int | str]],
    tax_rate_percent: float | int | str | Decimal,
    shipping_option: str = "standard",
    formatted: bool = False,
) -> Decimal | str:
    # Apply discounts first, then tax (correct order)
    discounted = pricing.apply_discounts(subtotal, discounts)
    taxed = pricing.apply_tax(discounted, tax_rate_percent)

    # Apply shipping surcharge based on option
    shipping_option_lower = shipping_option.lower()
    if shipping_option_lower == "pickup":
        total = taxed
    else:
        total = pricing.apply_shipping_surcharge(taxed, shipping_option_lower)

    return formatter.to_currency(total) if formatted else total
