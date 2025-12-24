# Order Processing Demo (Intentional Bugs)

This project simulates a mini order-processing pipeline for an e-commerce checkout. It pulls product data from a catalog, applies coupons, computes region-based tax, estimates shipping with weight-based pricing and oversize handling, and evaluates promotions with a rule engine. Three intentional functional defects are present to keep tests failing.

## Quickstart

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
pytest
```

## Scenario

- `src/order_processor.py` orchestrates catalog lookup, coupon logic, tax, and shipping.
- `src/catalog.py` loads product prices/weights from `data/products.json`.
- `src/discounts.py` handles percentage coupons with minimum subtotals.
- `src/taxes.py` applies region-based rates.
- `src/shipping.py` includes express fees and oversize surcharges.
- `src/promotions.py` runs promotion rules (intentionally greedy) when enabled.

## Intentional Defects

- Tax is calculated on the pre-discount subtotal instead of the discounted total.
- Oversize shipping surcharge is skipped because the heaviest item weight is not forwarded to the shipping calculator.
- Promotion engine uses a greedy first-match algorithm, so higher-value promotion combinations are skipped.

## Tests

`pytest` runs the failing cases in `tests/test_order_processor.py` that demonstrate both defects.

## Execution Guide

A single command to set up and run tests on Windows (PowerShell-compatible):

```bash
python -m venv .venv; .\.venv\Scripts\activate; pip install -r requirements.txt; pytest
```
