from decimal import Decimal
import sys
from pathlib import Path

# Add src to path for imports when running directly with pytest
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import order_processor  # noqa: E402  pylint: disable=wrong-import-position


def test_tax_should_use_discounted_subtotal():
    order = [
        {"product_id": "laptop-15", "quantity": 1},
        {"product_id": "mouse-wireless", "quantity": 2},
    ]
    total = order_processor.calculate_order_total(
        order_items=order,
        coupon_code="SAVE10",
        destination_zip="94105",
        region="CA",
        speed="standard",
    )
    # Expected: subtotal 1250.00, 10% coupon => 1125.00, tax @8.25% => 92.81, shipping => 7.32 => 1225.13
    assert total == Decimal("1225.13")


def test_oversize_shipping_surcharge_missing():
    order = [
        {"product_id": "standing-desk", "quantity": 1},
    ]
    total = order_processor.calculate_order_total(
        order_items=order,
        coupon_code=None,
        destination_zip="98052",
        region="WA",
        speed="standard",
    )
    # Expected: subtotal 450.00, tax @10.10% => 45.45, shipping weight 32kg + oversize surcharge => 55.60, total => 551.05
    assert total == Decimal("551.05")


def test_promotions_should_choose_best_combo():
    order = [
        {"product_id": "laptop-15", "quantity": 1},
        {"product_id": "standing-desk", "quantity": 1},
    ]
    total = order_processor.calculate_order_total(
        order_items=order,
        coupon_code=None,
        destination_zip="10001",
        region="XX",  # no tax for isolation
        speed="standard",
        enable_promotions=True,
    )
    # Best promo should be 15% off the laptop+desk bundle => 247.50 discount. Greedy engine takes the first rule (50 off), inflating total.
    # Expected: discounted subtotal 1402.50 + shipping 32.60 => 1435.10
    assert total == Decimal("1435.10")
