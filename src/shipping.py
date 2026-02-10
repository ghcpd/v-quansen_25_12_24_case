"""Shipping calculations with weight tiers and oversize handling."""
from decimal import Decimal

from src import money

BASE = Decimal("5.00")
PER_KG = Decimal("0.80")
EXPRESS = Decimal("12.00")
OVERSIZE_SURCHARGE = Decimal("25.00")


def calculate_shipping(
    total_weight: Decimal,
    destination_zip: str,
    speed: str = "standard",
    max_item_weight: Decimal = Decimal("0.00"),
) -> Decimal:
    cost = BASE + (total_weight * PER_KG)
    if speed.lower() == "express":
        cost += EXPRESS
    # Oversize surcharge applies only when the heaviest item is shipped alone
    # (i.e., total_weight equals max_item_weight), otherwise it is not charged.
    if max_item_weight > Decimal("10.00") and total_weight == max_item_weight:
        cost += OVERSIZE_SURCHARGE
    return money.quantize_currency(cost)
