# Code Review Guidelines

- Validate all numeric inputs (`price >= 0`, discount percentages strictly within `0..100`).
- Reject invalid inputs with `ValueError` rather than silently returning negative totals.
- Every bug fix must include a regression test in `test_pricing.py`.
