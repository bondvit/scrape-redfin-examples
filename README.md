# Scrape Redfin — examples

Runnable examples for the **[Redfin Scraper — Properties, Prices & Real Estate Data](https://apify.com/bovi/redfin-scraper)** on Apify.

Scrape Redfin real estate listings by city, ZIP code, county, or any Redfin search URL. Returns price, beds, baths, sqft, lot size, year built, days on market, coordinates, and more via Redfin's internal stingray JSON API. No proxy required for most regions. Pay per property.

## What you get per record
`address` · `baths` · `beds` · `city` · `days_on_market` · `latitude` · `longitude` · `lot_size` · `parse_confidence` · `price` · `property_id` · `property_type` · `scraped_at` · `sqft` · `state` · `status` · `url` · `warnings` · `year_built` · `zip`

## Quickstart
1. Get your Apify token: <https://console.apify.com/account/integrations>
2. Run a language example below. Both call the actor and print the results.

| Example | File |
|---|---|
| Python (`apify-client`) | [`examples/python/run.py`](examples/python/run.py) |
| JavaScript (`apify-client`) | [`examples/javascript/run.js`](examples/javascript/run.js) |
| Sample output (real records) | [`examples/sample_output.json`](examples/sample_output.json) |

## Example input
```json
{
  "locations": [
    "https://www.redfin.com/city/30818/TX/Austin"
  ],
  "maxResults": 500,
  "minPrice": 0,
  "maxPrice": 0,
  "minBeds": 0,
  "proxyConfiguration": {
    "useApifyProxy": false
  },
  "statusFilter": "active",
  "pageSize": 350
}
```

## Links
- **Actor on Apify Store:** <https://apify.com/bovi/redfin-scraper>
- **Apify client docs:** [Python](https://docs.apify.com/api/client/python/) · [JavaScript](https://docs.apify.com/api/client/js/)

---
_MIT-licensed examples. The actor runs on the caller's Apify account (you pay platform compute + per-result)._
