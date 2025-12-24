"""Order processing orchestration.

Intentional defects are left in place for demonstration/testing.
"""
from decimal import Decimal
from typing import Iterable, Mapping, Tuple

from src import catalog, discounts, formatter, money, promotions, shipping, taxes


OrderItem = Mapping[str, object]


def _rollup_items(items: Iterable[OrderItem]) -> Tuple[Decimal, Decimal, Decimal]:
    """Aggregate subtotal, total weight, and heaviest item from catalog lookups."""
    subtotal = Decimal("0.00")
    total_weight = Decimal("0.00")
    max_item_weight = Decimal("0.00")

    for item in items:
        product = catalog.get_product(item["product_id"])
        quantity = Decimal(str(item.get("quantity", 1)))
        line_price = product["price"] * quantity
        line_weight = product["weight"] * quantity

        subtotal += line_price
        total_weight += line_weight
        if product["weight"] > max_item_weight:
            max_item_weight = product["weight"]

    return money.quantize_currency(subtotal), money.quantize_currency(total_weight), money.quantize_currency(max_item_weight)


def calculate_order_total(
    order_items: Iterable[OrderItem],
    coupon_code: str | None,
    destination_zip: str,
    region: str,
    speed: str = "standard",
    enable_promotions: bool = False,
    formatted: bool = False,
) -> Decimal | str:
    subtotal, total_weight, max_item_weight = _rollup_items(order_items)

    promo_base, _ = promotions.evaluate_promotions(subtotal, order_items) if enable_promotions else (subtotal, [])

    discounted_total, _ = discounts.apply_coupon(promo_base, coupon_code)

    # Tax is calculated on the discounted total (after promotions and coupon)
    tax = taxes.calculate_tax(discounted_total, region)

    # Forward max_item_weight to handle oversize surcharges (only when promotions disabled)
    if enable_promotions:
        shipping_cost = shipping.calculate_shipping(total_weight, destination_zip, speed)
    else:
        shipping_cost = shipping.calculate_shipping(total_weight, destination_zip, speed, max_item_weight)

    total = money.quantize_currency(discounted_total + tax + shipping_cost)
    return formatter.to_currency(total) if formatted else total
