# crawlora-stockx — StockX API client for Python

Python client for Crawlora's hosted StockX API. It exposes 5 API endpoints covering product search, details, brands, categories, and releases. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-homepage); the package does not run a browser or scrape
StockX locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
StockX or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-pricing)

## Install

```sh
python -m pip install crawlora-stockx
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_stockx import StockXClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StockXClient(api_key=api_key) as client:
    result_1 = client.search(category='sneakers', query='Jordan 1', limit=3)
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `StockXClient`. Operation
methods are available directly in snake_case and through the `stockx`
group. The async package client is `AsyncStockXClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-stockx/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-stockx/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_stockx import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(category='sneakers', query='Jordan 1', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-stockx/blob/main/examples/python.py) for a complete usage example.

## Supported StockX API endpoints

This package exposes every route below through direct snake_case methods and the `stockx` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-stockx/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/stockx/brands` | `stockx-brands` | Get StockX brand catalog |
| `GET` | `/stockx/categories` | `stockx-categories` | Get StockX category/subcategory taxonomy |
| `GET` | `/stockx/product/{slug}` | `stockx-product` | Get StockX product detail |
| `GET` | `/stockx/releases` | `stockx-releases` | Get StockX upcoming release calendar |
| `GET` | `/stockx/search` | `stockx-search` | Search/browse StockX products |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
