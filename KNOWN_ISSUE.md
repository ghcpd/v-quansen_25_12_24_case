# Known Issues

## Summary
Three functional defects are intentionally left in the current flow:

1. **Tax ordering**: `calculate_order_total` applies tax to the pre-discount subtotal instead of the discounted total, inflating tax and final totals when coupons are used.
2. **Missing oversize surcharge**: The heaviest item weight is not forwarded to shipping calculations, so oversize shipments skip the required surcharge.
3. **Greedy promotions**: `evaluate_promotions` returns after the first matching rule, so higher-value promotion combinations are skipped.

## Trigger
Run the failing tests in `tests/test_order_processor.py` to observe each defect:
- `test_tax_should_use_discounted_subtotal` — tax ordering issue
- `test_oversize_shipping_surcharge_missing` — oversize surcharge issue
- `test_promotions_should_choose_best_combo` — greedy promotion selection
