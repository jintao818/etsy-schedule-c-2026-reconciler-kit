# Etsy 2026 Schedule C Bookkeeping & Offsite Ads Profit-Bleed Kit (MIT)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-jintao818-etsy-schedule-c-2026-reconciler-kit-0dd99563/badge.svg)](https://www.tensorblock.co/mcp/servers/github-jintao818-etsy-schedule-c-2026-reconciler-kit-0dd99563)

> **Diagnostic-First Positioning (Free Sample Audit -> Paid Complete Remediation & Automation):** This MIT starter diagnoses Offsite Ads margin bleed on sample exports. For full-year bookkeeping automation, offline audit packs (**$29**), or **48h async Etsy/Shopify -> QuickBooks/n8n automation ($149, zero calls)**, upgrade via [Apify Production MCP](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp?utm_source=github&utm_medium=readme&utm_campaign=diagnostic_paywall) or [Contra ($149 Async)](https://contra.com/w/w_wa_m1lqs6cs?utm_source=github&utm_medium=readme&utm_campaign=diagnostic_paywall).


[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MCP Server](https://img.shields.io/badge/MCP-Streamable%20HTTP-blue.svg)](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp)
[![Apify Store](https://img.shields.io/badge/Apify%20Store-Try%20Pre--Filled%20Demo-00A88F.svg)](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp)
[![Pricing](https://img.shields.io/badge/Pricing-%240.01%E2%80%93%240.015%2Fcall%20PPE-orange.svg)](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp)

Deterministic **sample Etsy CSVs**, **IRS Schedule C mapping cheatsheet**, and a **zero-dependency local Offsite Ads (12% / 15%) profit-bleed calculator** for Etsy sellers, ecommerce bookkeepers, and AI tax agents (Claude Desktop, Cursor, n8n).

> **1-Click Pre-Filled Cloud Tryout (Zero Setup):** Open **[Etsy CSV & Schedule C Reconciler MCP on Apify Store](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp)** and hit **Start** — a pre-filled Etsy Monthly Statement CSV runs end-to-end Schedule C reconciliation, duplicate removal, and pass-through sales tax isolation in ~3 seconds.
>
> - **Apify Store**: https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp
> - **Streamable HTTP MCP Endpoint**: `https://jintao--etsy-csv-schedule-c-reconciler-mcp.apify.actor/mcp`


## Zero-Config 1-Click Cloud Demo (Pre-Filled Etsy CSV)

| Path | Setup | What Runs Immediately | Cost | Direct Link |
| :--- | :---: | :--- | :---: | :--- |
| **1-Click Pre-Filled Demo (Apify Store)** | **0 sec** | Ships with a built-in 5-row Etsy Monthly Statement CSV — click **Start** for instant IRS Schedule C buckets, Offsite Ads 12%/15% audit & duplicate removal | **~$0.035/run** (covered ~140x by Apify's free `$5/mo` credit) | [Run Pre-Filled Etsy Demo](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp?utm_source=github&utm_medium=readme&utm_campaign=zero_config_sync) |
| **Full Production Batch / Standby MCP** | **Paste CSV or `/mcp`** | Up to 2,500 rows/run, QuickBooks/Xero/Wave export, Claude/Cursor/n8n Standby MCP | **$0.01–$0.015/call** (Pay-Per-Event) | [Open Apify MCP Server](https://apify.com/jintao/etsy-csv-schedule-c-reconciler-mcp?utm_source=github&utm_medium=readme&utm_campaign=zero_config_sync) |

## Free Local MIT Kit vs. Hosted Apify Cloud MCP (Pricing Comparison)

| Capability | Free Local MIT Kit (This Repo) | Hosted Apify Cloud MCP (Pay-Per-Event) |
| :--- | :---: | :---: |
| **Sample Etsy CSVs + Schedule C Cheatsheet** | Included (MIT) | Built-in Pre-Filled Demo |
| **Single-Item 12%/15% Offsite Ads Break-Even CLI** | Included (`quick_offsite_ads_check.py`) | **Full Statement & Multi-SKU Bleed Audit (`$0.01/call`)** |
| **Full Statement Reconciliation (Up to 2,500 Rows + Dedup)** | — | **Automated (`$0.015/run`)** |
| **CWE-1236-Safe QuickBooks / Xero / Wave / Schedule C Exports** | — | **Automated (`$0.01/export`)** |
| **Monthly Subscription Fee** | `$0` | **`$0/mo` (Strict Pay-Per-Event; invalid inputs never charged)** |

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

## Companion 2026–2027 Ecommerce Tax & Automation MCP Suite (All Pay-Per-Event Active)

- **Stripe & Shopify 2026 Form 1099-K & Payout Fee Reconciler MCP**: [Apify Store](https://apify.com/jintao/stripe-shopify-1099k-reconciler-mcp) | [MIT Starter Kit](https://github.com/jintao818/stripe-shopify-1099k-2026-kit)
- **US SaaS Sales Tax Nexus & 2027 CA SB 122 MCP**: [Apify Store](https://apify.com/jintao/us-saas-sales-tax-nexus-mcp) | [MIT Starter Kit](https://github.com/jintao818/us-saas-sales-tax-2027-ca-sb122-kit)
- **2027 AI API & SaaS Sunset Auditor MCP**: [Apify Store](https://apify.com/jintao/api-sunset-2027-auditor-mcp) | [MIT n8n Templates](https://github.com/jintao818/n8n-2027-api-sunset-auditor)

## License & Disclaimer

MIT License. Informational bookkeeping and IRS Schedule C preparation reference only; not formal CPA or legal tax advice.
