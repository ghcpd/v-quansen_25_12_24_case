Fixes applied — summary

What was wrong
- Discounts/tax ordering: invoice_service applied tax before discounts, causing tax to be calculated on the pre-discount subtotal.
- Express shipping: invoice_service bypassed shipping surcharge for non-pickup options.
- Order tax & oversize shipping: order_processor calculated tax on the pre-discount subtotal and failed to forward the heaviest-item weight to shipping, so oversize surcharge was never applied.
- Promotion selection: promotions.evaluate_promotions used a greedy early-exit and returned the first matching rule; a later, higher-value promotion was ignored.

What I changed (minimal, targeted)
- invoice_service: apply discounts before tax; ensure shipping surcharges (including "express") are applied.
- order_processor: compute tax on the discounted subtotal and forward max_item_weight to shipping.calculate_shipping.
- promotions: choose the single highest-value applicable promotion instead of returning the first match.
- Added this FIXES.md to document the root causes and fixes.

Why
- Changes restore the intended business rules asserted by the test-suite: discounts reduce the taxable base; express/oversize shipping surcharges must be charged; promotion engine should pick the best discount.

How to run tests (Windows)
- From repository root run:
  python -m pytest -q

Files modified
- src/invoice_service.py
- src/order_processor.py
- src/promotions.py
- FIXES.md
