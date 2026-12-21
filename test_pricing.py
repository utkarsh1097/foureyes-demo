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


if __name__ == "__main__":
    unittest.main()
