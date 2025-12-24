from decimal import Decimal
import sys
from pathlib import Path

# Add src to path for imports when running directly with pytest
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import invoice_service  # noqa: E402  pylint: disable=wrong-import-position


def test_discount_applied_before_tax():
    total = invoice_service.calculate_total(
        subtotal=120,
        discounts=[{"type": "fixed", "value": "20"}],
        tax_rate_percent=10,
        shipping_option="pickup",
    )
    # Expected flow: (120 - 20) = 100 → tax 10% = 110.00
    assert total == Decimal("110.00")


def test_express_shipping_adds_surcharge():
    total = invoice_service.calculate_total(
        subtotal=50,
        discounts=[],
        tax_rate_percent=0,
        shipping_option="express",
    )
    # Expected flow: no discounts, no tax, express surcharge +15.00 => 65.00
    assert total == Decimal("65.00")
