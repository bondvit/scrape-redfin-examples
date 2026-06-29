"""
redfin-scraper — Python example.

    pip install apify-client
    export APIFY_TOKEN=...        # https://console.apify.com/account/integrations
    python run.py

Docs: https://apify.com/bovi/redfin-scraper
"""
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {   'locations': ['https://www.redfin.com/city/30818/TX/Austin'],
    'maxResults': 500,
    'minPrice': 0,
    'maxPrice': 0,
    'minBeds': 0,
    'proxyConfiguration': {'useApifyProxy': False},
    'statusFilter': 'active',
    'pageSize': 350}

run = client.actor("bovi/redfin-scraper").call(run_input=run_input)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
