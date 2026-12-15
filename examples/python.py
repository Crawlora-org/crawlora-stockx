import os

from crawlora_stockx import StockXClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StockXClient(api_key=api_key) as client:
    search = client.search(category='sneakers', query='Jordan 1', limit=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
