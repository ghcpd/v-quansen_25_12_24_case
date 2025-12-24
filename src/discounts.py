"""Coupon and discount logic."""
from decimal import Decimal
from typing import Tuple

from src import money

COUPONS = {
    "SAVE10": {"type": "percent", "value": Decimal("10"), "min_subtotal": Decimal("100")},
    "VIP20": {"type": "percent", "value": Decimal("20"), "min_subtotal": Decimal("500")},
}


def apply_coupon(subtotal: Decimal, coupon_code: str | None) -> Tuple[Decimal, Decimal]:
    """Return (discounted_subtotal, discount_amount)."""
    if not coupon_code:
        return subtotal, Decimal("0.00")

    coupon = COUPONS.get(coupon_code.upper())
    if not coupon:
        return subtotal, Decimal("0.00")

    min_subtotal = coupon.get("min_subtotal", Decimal("0"))
    if subtotal < min_subtotal:
        return subtotal, Decimal("0.00")

    if coupon["type"] == "percent":
        discount_amount = subtotal * coupon["value"] / Decimal("100")
        discounted = subtotal - discount_amount
        return money.quantize_currency(discounted), money.quantize_currency(discount_amount)

    return subtotal, Decimal("0.00")
