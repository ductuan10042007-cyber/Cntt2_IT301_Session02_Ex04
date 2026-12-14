import unittest
from bang_gia import top_prices, average_price, cheapest_after_discount


class TestBangGia(unittest.TestCase):

    def test_top_prices(self):
        prices = [259000, 99000, 1490000, 459000, 189000]
        original = prices.copy()

        result = top_prices(prices, 3)

        self.assertEqual(result, [1490000, 459000, 259000])
        self.assertEqual(prices, original)

    def test_average_price(self):
        prices = [259000, 99000, 1490000, 459000, 189000]
        original = prices.copy()

        result = average_price(prices)

        self.assertEqual(result, 499200.0)
        self.assertEqual(prices, original)

    def test_average_empty_list(self):
        self.assertIsNone(average_price([]))

    def test_cheapest_after_discount(self):
        prices = [259000, 99000, 1490000, 459000, 189000]
        original = prices.copy()

        result = cheapest_after_discount(prices, 10)

        self.assertEqual(result, 89100)
        self.assertEqual(prices, original)

    def test_cheapest_empty_list(self):
        self.assertIsNone(cheapest_after_discount([], 10))


if __name__ == "__main__":
    unittest.main()