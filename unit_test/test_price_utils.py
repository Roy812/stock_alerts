import unittest

from utils.price_utils import calculate_percentage_changes_from_first


class PriceUtilsTests(unittest.TestCase):
    def test_calculates_changes_relative_to_first_price(self):
        result = calculate_percentage_changes_from_first(["100", "110", "90"])

        self.assertEqual(result, [0.0, 10.0, -10.0])

    def test_empty_prices_returns_empty_list(self):
        self.assertEqual(calculate_percentage_changes_from_first([]), [])

    def test_zero_starting_price_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_percentage_changes_from_first(["0", "100"])


if __name__ == "__main__":
    unittest.main()
