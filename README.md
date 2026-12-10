# Etsy 2026 Schedule C Bookkeeping & Offsite Ads Profit-Bleed Kit (MIT)

Deterministic **sample Etsy CSVs**, **IRS Schedule C mapping cheatsheet**, and a **zero-dependency local Offsite Ads (12% / 15%) profit-bleed calculator** for Etsy sellers, ecommerce bookkeepers, and AI tax agents (Claude Desktop, Cursor, n8n).

> Need to reconcile full **Etsy Monthly Statement CSVs** (up to 2,500 rows), deduplicate overlapping exports, isolate pass-through Marketplace Facilitator sales tax, and export **QuickBooks Online / Xero / Wave / IRS Schedule C** CSVs automatically?
> Use the hosted Pay-Per-Event Apify Cloud Actor & Streamable HTTP MCP Server:
>
> - **Apify Store**: https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp
> - **Streamable HTTP MCP Endpoint**: `https://jintao--etsy-csv-schedule-c-reconciler-mcp.apify.actor/mcp`

---

## Why Etsy Bookkeeping Breaks at Tax Time

1. **Embedded Fees Hide Gross Sales**: Etsy's payout deposit is net of listing fees ($0.20), 6.5% transaction fees, 3% + $0.25 payment processing fees, shipping labels, and Offsite Ads. Recording bank deposits directly as income understates both IRS Schedule C Line 1 (Gross Receipts) and deductible expenses.
2. **Marketplace Facilitator Sales Tax Double-Counting**: Etsy collects and remits state sales tax on behalf of sellers in most US states. Counting pass-through sales tax in Schedule C Line 1 causes sellers to overpay federal income tax.
3. **12% / 15% Offsite Ads Underwater Orders**: Once a shop crosses `$10,000` trailing 12-month revenue, Offsite Ads becomes mandatory at **12%** (or **15%** under `$10,000`, capped at `$100/order`). Combined with core Etsy fees (`6.5%` + `3% + $0.25` + `$0.20`) and COGS, low-margin orders silently turn negative.

---

## IRS Schedule C Bucket Mapping Cheatsheet

| Etsy Statement `Type` / Fee | IRS Schedule C Line | Accounting Treatment |
| :--- | :--- | :--- |
| `Sale` (Gross order amount, ex-sales tax) | **Line 1** (Gross Receipts) | Taxable operating revenue |
| `Refund` / Partial refund | **Line 2** (Returns & Allowances) | Reduces gross receipts |
| `Marketing` (Etsy Ads & Offsite Ads 12%/15%) | **Line 8** (Advertising) | Deductible operating expense |
| `Fee` (Listing, Transaction 6.5%, Payment Processing 3%+$0.25) | **Line 10** (Commissions & Fees) | Deductible operating expense (net of fee credits) |
| `VAT` / Regulatory Operating Fee | **Line 23** (Taxes & Licenses) | Deductible seller tax/fee |
| `Shipping` (USPS / UPS / FedEx labels) | **Line 27a** (Other / Postage) | Deductible expense (net of label credits) |
| `Tax` (Marketplace Facilitator Sales Tax) | **Memo Only (Pass-Through)** | Excluded from P&L operating profit |
| `Deposit` / Payout to bank | **Balance Sheet Transfer** | Excluded from P&L revenue/expense |

---

## Included in This Free MIT Starter Kit

- [`samples/sample_etsy_monthly_statement_2026.csv`](samples/sample_etsy_monthly_statement_2026.csv): Realistic sanitized Etsy Monthly Statement CSV covering gross sales, payment processing fees, transaction fees, mandatory 12% & 15% Offsite Ads fees, pass-through sales tax, refunds, shipping labels, bank payout, and an intentional duplicate overlap row.
- [`samples/sample_etsy_sold_orders_2026.csv`](samples/sample_etsy_sold_orders_2026.csv): Realistic sanitized Etsy Sold Orders CSV for order-level margin checks.
- [`scripts/quick_offsite_ads_check.py`](scripts/quick_offsite_ads_check.py): Zero-dependency Python 3 CLI that checks whether an order goes underwater under 12% or 15% Offsite Ads and computes the exact minimum profitable item price.

### Quick Start (Local Python 3, Zero Dependencies)

```bash
python scripts/quick_offsite_ads_check.py --price 45 --cogs 18 --shipping-cost 6.50 --rate 0.15
```

Example output flags underwater profit margin and prints the minimum break-even price required to absorb 12% or 15% Offsite Ads + core Etsy fees.

---

## Full Automated Reconciliation via Hosted MCP (Cursor / Claude Desktop / n8n)

For full multi-month statement deduplication, CWE-1236 formula-safe exports (**QuickBooks Online, Xero, Wave, IRS Schedule C Summary**), and automated AI Agent workflows, connect directly to the hosted Apify MCP server (`$0.01–$0.015/call`, zero proxy overhead, invalid inputs never charged):

### Cursor (`.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "etsy-csv-schedule-c-reconciler": {
      "url": "https://jintao--etsy-csv-schedule-c-reconciler-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "etsy-csv-schedule-c-reconciler": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://jintao--etsy-csv-schedule-c-reconciler-mcp.apify.actor/mcp",
        "--header",
        "Authorization: Bearer <YOUR_APIFY_TOKEN>"
      ]
    }
  }
}
```

### n8n AI Agent (`MCP Client Tool` Node)

- **Endpoint**: `https://jintao--etsy-csv-schedule-c-reconciler-mcp.apify.actor/mcp`
- **Auth**: Header `Authorization: Bearer <YOUR_APIFY_TOKEN>`
- **Tools**: `reconcile_etsy_statement_csv`, `audit_etsy_offsite_ads_bleed`, `convert_etsy_to_bookkeeping_csv`

---

## License & Disclaimer

MIT License. Informational bookkeeping and IRS Schedule C preparation reference only; not formal CPA or legal tax advice.
