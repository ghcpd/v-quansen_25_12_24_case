"""Region-based tax calculation."""
from decimal import Decimal

from src import money

TAX_RATES = {
    "CA": Decimal("8.25"),
    "NY": Decimal("8.875"),
    "WA": Decimal("10.10"),
}


def calculate_tax(amount: Decimal, region: str) -> Decimal:
    rate = TAX_RATES.get(region.upper(), Decimal("0"))
    taxed = amount * rate / Decimal("100")
    return money.quantize_currency(taxed)
