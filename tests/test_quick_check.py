import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from quick_offsite_ads_check import evaluate_order


class TestQuickOffsiteAdsCheck(unittest.TestCase):
    def test_underwater_order_flagged(self):
        res = evaluate_order(price=45.0, cogs=26.0, shipping_cost=9.5, offsite_rate=0.15)
        self.assertTrue(res["is_underwater"])
        self.assertLess(res["net_profit_usd"], 0)
        self.assertGreater(res["min_breakeven_price_usd"], 45.0)

    def test_profitable_order_12pct(self):
        res = evaluate_order(price=100.0, cogs=25.0, shipping_cost=5.4, offsite_rate=0.12)
        self.assertFalse(res["is_underwater"])
        self.assertAlmostEqual(res["etsy_fees_usd"]["offsite_ads"], 12.0)
        self.assertGreater(res["net_profit_usd"], 45.0)

    def test_offsite_ads_cap_100(self):
        res = evaluate_order(price=1200.0, cogs=300.0, shipping_cost=20.0, offsite_rate=0.15)
        self.assertEqual(res["etsy_fees_usd"]["offsite_ads"], 100.0)


if __name__ == "__main__":
    unittest.main()
