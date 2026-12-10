#!/usr/bin/env python3
"""
Quick zero-dependency Etsy Offsite Ads (12% / 15%) profit-bleed checker.
For full multi-month Etsy CSV deduplication, Schedule C reconciliation, and
QuickBooks / Xero / Wave exports, use the hosted Apify MCP:
https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp
"""

import argparse
import json
import math
import sys

ETSY_TRANSACTION_RATE = 0.065
ETSY_PAYMENT_RATE = 0.03
ETSY_PAYMENT_FIXED = 0.25
ETSY_LISTING_FIXED = 0.20
OFFSITE_ADS_CAP = 100.0


def evaluate_order(price: float, cogs: float, shipping_cost: float, offsite_rate: float) -> dict:
    if not all(math.isfinite(x) for x in (price, cogs, shipping_cost, offsite_rate)):
        raise ValueError("All numeric inputs must be finite.")
    if price <= 0 or cogs < 0 or shipping_cost < 0:
        raise ValueError("Price must be > 0; COGS and shipping cost must be >= 0.")
    if offsite_rate not in (0.12, 0.15):
        raise ValueError("Offsite Ads rate must be 0.12 (mandatory >=$10k/yr) or 0.15 (<$10k/yr).")

    tx_fee = round(price * ETSY_TRANSACTION_RATE, 2)
    pay_fee = round(price * ETSY_PAYMENT_RATE + ETSY_PAYMENT_FIXED, 2)
    offsite_fee = round(min(price * offsite_rate, OFFSITE_ADS_CAP), 2)
    total_etsy_fees = round(tx_fee + pay_fee + ETSY_LISTING_FIXED + offsite_fee, 2)
    net_profit = round(price - total_etsy_fees - cogs - shipping_cost, 2)
    margin_pct = round((net_profit / price) * 100.0, 2)

    fixed_costs = cogs + shipping_cost + ETSY_PAYMENT_FIXED + ETSY_LISTING_FIXED
    variable_rate = ETSY_TRANSACTION_RATE + ETSY_PAYMENT_RATE + offsite_rate
    breakeven_price = round(fixed_costs / (1.0 - variable_rate), 2)
    if breakeven_price * offsite_rate > OFFSITE_ADS_CAP:
        breakeven_price = round(
            (fixed_costs + OFFSITE_ADS_CAP) / (1.0 - ETSY_TRANSACTION_RATE - ETSY_PAYMENT_RATE), 2
        )

    return {
        "item_price_usd": round(price, 2),
        "cogs_usd": round(cogs, 2),
        "shipping_cost_usd": round(shipping_cost, 2),
        "offsite_ads_rate": offsite_rate,
        "etsy_fees_usd": {
            "listing": ETSY_LISTING_FIXED,
            "transaction_6_5pct": tx_fee,
            "payment_processing": pay_fee,
            "offsite_ads": offsite_fee,
            "total_fees": total_etsy_fees,
        },
        "effective_etsy_take_rate_pct": round((total_etsy_fees / price) * 100.0, 2),
        "net_profit_usd": net_profit,
        "net_margin_pct": margin_pct,
        "is_underwater": net_profit < 0,
        "min_breakeven_price_usd": breakeven_price,
        "hosted_full_csv_mcp": "https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp",
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Check Etsy Offsite Ads (12%/15%) profit bleed.")
    parser.add_argument("--price", type=float, required=True, help="Gross item price in USD")
    parser.add_argument("--cogs", type=float, default=0.0, help="Cost of goods sold in USD")
    parser.add_argument("--shipping-cost", type=float, default=0.0, help="Seller-paid shipping label cost in USD")
    parser.add_argument("--rate", type=float, default=0.12, choices=[0.12, 0.15], help="Offsite Ads fee rate (0.12 or 0.15)")
    args = parser.parse_args(argv)
    result = evaluate_order(args.price, args.cogs, args.shipping_cost, args.rate)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
