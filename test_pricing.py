import unittest

import pricing


class PricingTests(unittest.TestCase):
    def test_apply_tax_basic(self) -> None:
        self.assertEqual(pricing.apply_tax(100.0, 10.0), 110.0)

    def test_apply_tax_rejects_negative_subtotal(self) -> None:
        with self.assertRaises(ValueError):
            pricing.apply_tax(-1.0, 10.0)

    def test_apply_discount_basic(self) -> None:
        self.assertEqual(pricing.apply_discount(100.0, 20.0), 80.0)
        self.assertEqual(pricing.apply_discount(100.0, 0.0), 100.0)
        self.assertEqual(pricing.apply_discount(100.0, 100.0), 0.0)
        self.assertEqual(pricing.apply_discount(0.0, 50.0), 0.0)

    def test_apply_discount_rejects_invalid_inputs(self) -> None:
        with self.assertRaises(ValueError):
            pricing.apply_discount(-5.0, 10.0)
        with self.assertRaises(ValueError):
            pricing.apply_discount(100.0, -1.0)
        with self.assertRaises(ValueError):
            pricing.apply_discount(100.0, 150.0)

    def test_calculate_order_total_basic(self) -> None:
        self.assertEqual(
            pricing.calculate_order_total([40.0, 60.0], discount_pct=10.0, tax_rate_pct=10.0),
            99.0,
        )

    def test_calculate_order_total_empty_cart(self) -> None:
        self.assertEqual(pricing.calculate_order_total([]), 0.0)

    def test_calculate_order_total_rejects_negative_item(self) -> None:
        # Regression: a negative item used to pass when the subtotal stayed positive.
        with self.assertRaises(ValueError):
            pricing.calculate_order_total([100.0, -40.0])

    def test_calculate_order_total_rejects_non_finite_item(self) -> None:
        # Regression: nan and inf used to pass the "< 0" check.
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.assertRaises(ValueError):
                pricing.calculate_order_total([100.0, bad])

    def test_calculate_order_total_rejects_out_of_range_rates(self) -> None:
        for pct in (-1.0, 101.0):
            with self.assertRaises(ValueError):
                pricing.calculate_order_total([10.0], discount_pct=pct)
            with self.assertRaises(ValueError):
                pricing.calculate_order_total([10.0], tax_rate_pct=pct)

    def test_calculate_order_total_rounds_sequentially(self) -> None:
        # Documents the rounding convention: round after discount, then after tax.
        self.assertEqual(
            pricing.calculate_order_total([1.04], discount_pct=15.0, tax_rate_pct=8.25),
            0.95,
        )

    def test_helpers_reject_non_finite_amounts(self) -> None:
        with self.assertRaises(ValueError):
            pricing.apply_discount(float("nan"), 10.0)
        with self.assertRaises(ValueError):
            pricing.apply_tax(float("inf"), 10.0)


if __name__ == "__main__":
    unittest.main()
