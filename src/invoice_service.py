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
    # BUG 1: Tax is applied before discounts, so fixed-amount discounts reduce taxed totals instead of taxable totals.
    taxed = pricing.apply_tax(subtotal, tax_rate_percent)
    discounted = pricing.apply_discounts(taxed, discounts)

    # BUG 2: Express shipping never applies its surcharge (missing feature path).
    shipping_option_lower = shipping_option.lower()
    if shipping_option_lower == "pickup":
        total = discounted
    elif shipping_option_lower == "standard":
        total = pricing.apply_shipping_surcharge(discounted, "standard")  # returns unchanged
    else:
        total = discounted  # express (and others) bypass surcharge entirely

    return formatter.to_currency(total) if formatted else total
