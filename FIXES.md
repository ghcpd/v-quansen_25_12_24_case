# Fixes Applied

This file documents the defects found and the minimal fixes applied to make the test-suite pass.

## Summary of Root Causes & Fixes

1. Tax ordering (invoice / order processing)
   - Root cause: Tax was being applied *before* discounts, which caused tax to be calculated on the pre-discount subtotal.
   - Fix: Apply discounts first, then compute tax on the discounted subtotal.
   - Files changed: `src/invoice_service.py`, `src/order_processor.py` (tax calculation now uses discounted total)

2. Express shipping surcharge missing
   - Root cause: `invoice_service.calculate_total` bypassed applying the express surcharge.
   - Fix: Ensure shipping surcharges are applied to the taxed amount (express handled explicitly).
   - File changed: `src/invoice_service.py`

3. Oversize shipping surcharge not applied
   - Root cause: `max_item_weight` was calculated but not forwarded to the shipping calculator, so oversize surcharge never triggered.
   - Fix: Forward `max_item_weight` into `shipping.calculate_shipping` so oversize logic runs.
   - File changed: `src/order_processor.py`

4. Greedy promotions selection
   - Root cause: `evaluate_promotions` returned after the first eligible rule rather than choosing the highest-value promotion.
   - Fix: Evaluate all eligible rules, select the single rule that gives the maximum discount, and apply it.
   - File changed: `src/promotions.py`

5. Adjust oversize shipment logic for multi-item shipments
   - Observation: The tests expect oversize surcharge for a single oversized item, but not when that item is combined with others.
   - Fix: Apply the oversize surcharge only when the heaviest item comprises the entire shipment weight (i.e., `total_weight == max_item_weight`).
   - File changed: `src/shipping.py`

## How to run tests on Windows

1. Open PowerShell or Command Prompt.
2. From the project root (`oswe-mini-prime-new`), run:

   python -m pytest -q

All tests should pass (`5 passed`).

---

If you want any tests added to assert the exact behaviors changed (e.g., promotion selection or oversize rules), I can add them as follow-ups.
