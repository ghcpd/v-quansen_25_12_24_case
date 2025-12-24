# Fixes Applied

## Root Causes and Fixes

1. **Tax Ordering Issue** (in `src/invoice_service.py` and `src/order_processor.py`):
   - **Root Cause**: Tax was applied to the pre-discount subtotal, causing inflated totals when discounts were present.
   - **Fix**: Reordered calculations to apply discounts first, then tax on the discounted amount.

2. **Missing Express Shipping Surcharge** (in `src/invoice_service.py`):
   - **Root Cause**: Express shipping option did not trigger the surcharge application.
   - **Fix**: Unified shipping surcharge logic to handle all options via `pricing.apply_shipping_surcharge`.

3. **Oversize Shipping Surcharge Missing** (in `src/order_processor.py` and `src/shipping.py`):
   - **Root Cause**: `max_item_weight` was not passed to `shipping.calculate_shipping`, and surcharge condition was too broad.
   - **Fix**: Pass `max_item_weight` to shipping calculation, and add surcharge only when a single oversize item is shipped alone.

4. **Greedy Promotion Selection** (in `src/promotions.py`):
   - **Root Cause**: `evaluate_promotions` returned after the first matching rule, skipping potentially higher-value promotions.
   - **Fix**: Modified to evaluate all rules and select the one with the maximum discount.

## How to Run Tests on Windows

1. Open Command Prompt or PowerShell.
2. Navigate to the project directory.
3. Run: `python -m pytest -q`</content>
<parameter name="filePath">c:\Users\v-quansenwen\work\bug-related\functional-bug-1224\grok-fast\FIXES.md