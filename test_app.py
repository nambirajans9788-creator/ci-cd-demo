
import unittest
from app import convert_amount


class TestCurrencyConverter(unittest.TestCase):

    def test_usd_to_inr(self):
        rates = {"INR": 85.0}
        result = convert_amount(100, rates, "INR")
        self.assertEqual(result, 8500.0)

    def test_unsupported_currency(self):
        rates = {"INR": 85.0}

        with self.assertRaises(ValueError):
            convert_amount(100, rates, "EUR")


if __name__ == "__main__":
    unittest.main()
