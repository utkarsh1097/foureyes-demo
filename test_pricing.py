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


if __name__ == "__main__":
    unittest.main()
