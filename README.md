# MegaZip OEM Auto, Motorcycle & Marine Parts Price & Stock API (`megazip-api`)

Official Python client for the [MegaZip OEM Auto, Motorcycle & Marine Parts Scraper](https://apify.com/faultcodewiki/megazip-scraper) on Apify.

Extract real-time USD OEM parts pricing, multi-warehouse availability (Japan & UAE), MSRP discounts, dispatch lead times, superseded replacement chains, and cross-reference part numbers across 13 major OEM catalogs (Toyota, Lexus, Honda, Nissan, Mitsubishi, Mazda, Subaru, Suzuki, Yamaha, Kawasaki, Hyundai, Kia, and Tohatsu).

## Key Features
- **Auto, Motorcycle & Marine OEM Coverage:** Supports passenger cars, motorcycles, ATVs, and marine outboard engines.
- **Multi-Warehouse Pricing (Japan & UAE):** Compares live checkout prices (`price_usd`), MSRP (`list_price_usd`), and shipping windows across fulfillment hubs.
- **Credit-Safe Default:** Out-of-stock and invalid part numbers are excluded from the billable dataset by default (`includeOutOfStock=False`).
- **Zero Proxy or Browser Setup:** Runs cleanly on Apify cloud infrastructure at 256 MB RAM.

## Installation
```bash
pip install megazip-api
```

## Quick Start
1. Get your free Apify API token ($5/month free credits included) at **Apify Console → Settings → Integrations**.
2. View or test the Actor directly: [faultcodewiki/megazip-scraper](https://apify.com/faultcodewiki/megazip-scraper).

```python
from megazip_api import MegaZipClient

# Initialize with your Apify API token
client = MegaZipClient(api_token="apify_api_YOUR_TOKEN_HERE")

# Batch-search OEM part numbers (supports up to 2,000 queries per run)
results = client.search_parts(
    [
        "04465-33471",
        "Yamaha 6E5-45945-01-00",
    ],
    includeOutOfStock=False,
    maxItems=100,
)

for item in results:
    print(
        f"{item.get('part_number')} | {item.get('brand')} | "
        f"${item.get('price_usd')} ({item.get('ships_from')}) | "
        f"{item.get('lead_time')}"
    )
```

## No-Code / Excel Export Option
Need to price an OEM parts list without writing code? Run bulk lookups directly in your browser and export to Excel (`.xlsx`) or CSV:
- **Apify Store (Direct Run):** https://apify.com/faultcodewiki/megazip-scraper

## Related Industrial & OEM Parts Tools
- **PartSouq OEM Auto Parts Scraper:** https://apify.com/faultcodewiki/partsouq-scraper
- **MISUMI USA Industrial Parts & BOM Scraper:** https://apify.com/faultcodewiki/misumi-usa-scraper
