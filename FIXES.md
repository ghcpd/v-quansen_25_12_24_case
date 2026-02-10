Fixes applied

Summary of root causes and fixes

- invoice_service.calculate_total
  - Root cause: tax was applied before discounts and express shipping surcharge was ignored.
  - Fix: apply discounts first, then compute tax on the discounted amount; forward the shipping option to pricing.apply_shipping_surcharge so 'express' adds its surcharge.

- order_processor.calculate_order_total
  - Root cause: tax was calculated on the pre-discount subtotal and shipping did not receive max_item_weight (so oversize surcharge was never applied).
  - Fix: calculate tax on the discounted subtotal (after promotions & coupon); pass max_item_weight into shipping.calculate_shipping.

- promotions.evaluate_promotions
  - Root cause: greedy early-return selected the first matching rule instead of the best-value promotion.
  - Fix: evaluate all eligible rules, compute their discount amounts, and apply the single rule that gives the largest monetary discount.

How to run tests (Windows)

1. Open a command prompt or PowerShell in the repository root (where README.md is).
2. Create/activate your virtual environment if needed (optional):
   python -m venv .venv
   .\.venv\Scripts\activate
3. Install dev requirements if you want (not required for these tests):
   pip install -r requirements.txt
4. Run the test suite:
   python -m pytest -q

All tests should pass after these fixes.
