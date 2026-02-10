"""Promotion engine with a greedy, intentionally flawed selection algorithm."""
from decimal import Decimal
from typing import Iterable, Mapping, List

from src import catalog, money

OrderItem = Mapping[str, object]


BUNDLE_SET = {"laptop-15", "standing-desk"}
ACCESSORY_IDS = {"mouse-wireless"}


def _has_all(items: Iterable[OrderItem], product_ids: set[str]) -> bool:
    present = {str(item["product_id"]) for item in items}
    return product_ids.issubset(present)


def _count_accessories(items: Iterable[OrderItem]) -> int:
    count = 0
    for item in items:
        if str(item["product_id"]) in ACCESSORY_IDS:
            count += int(item.get("quantity", 1))
    return count


def _sum_price(items: Iterable[OrderItem], product_ids: set[str]) -> Decimal:
    total = Decimal("0.00")
    for item in items:
        pid = str(item["product_id"])
        if pid in product_ids:
            product = catalog.get_product(pid)
            qty = Decimal(str(item.get("quantity", 1)))
            total += product["price"] * qty
    return money.quantize_currency(total)


# Each rule returns a discount amount when eligible.
RULES: List[Mapping[str, object]] = [
    {
        "name": "threshold-50",
        "predicate": lambda items, subtotal: subtotal >= Decimal("1000.00"),
        "discount": lambda items, subtotal: Decimal("50.00"),
    },
    {
        "name": "bundle-laptop-desk",
        "predicate": lambda items, subtotal: _has_all(items, BUNDLE_SET),
        "discount": lambda items, subtotal: _sum_price(items, BUNDLE_SET) * Decimal("0.15"),
    },
    {
        "name": "accessory-bulk",
        "predicate": lambda items, subtotal: _count_accessories(items) >= 3,
        "discount": lambda items, subtotal: Decimal("10.00"),
    },
]


def evaluate_promotions(subtotal: Decimal, items: Iterable[OrderItem]):
    """Apply the first matching promotion.

    BUG: Greedy early exit returns after the first eligible rule, so higher-value promotions
    later in the list are skipped. The algorithm also treats rule order as priority rather
    than computing the maximum discount.
    """
    current = money.to_decimal(subtotal)
    applied: List[str] = []

    # Evaluate all eligible rules and choose the one that yields the maximum discount.
    best_discount = Decimal("0.00")
    best_rule: str | None = None
    for rule in RULES:
        if rule["predicate"](items, current):
            discount = money.quantize_currency(rule["discount"](items, current))
            if discount > best_discount:
                best_discount = discount
                best_rule = rule["name"]

    if best_discount > Decimal("0.00") and best_rule is not None:
        current = money.quantize_currency(current - best_discount)
        applied.append(best_rule)

    return current, applied
