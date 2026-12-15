# Crawlora StockX API client for Ruby (`crawlora-stockx`)

This Ruby gem calls Crawlora's hosted StockX API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering product search, details, brands, categories, and releases; it does not call or scrape StockX directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-pricing)

## Install

```ruby
gem "crawlora-stockx"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/stockx"

client = Crawlora::Stockx::Client.new
result = client.request("stockx-search", JSON.parse("{\"category\": \"sneakers\", \"query\": \"Jordan 1\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Stockx::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported StockX API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-stockx/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/stockx/brands` | `stockx-brands` | Get StockX brand catalog |
| `GET` | `/stockx/categories` | `stockx-categories` | Get StockX category/subcategory taxonomy |
| `GET` | `/stockx/product/{slug}` | `stockx-product` | Get StockX product detail |
| `GET` | `/stockx/releases` | `stockx-releases` | Get StockX upcoming release calendar |
| `GET` | `/stockx/search` | `stockx-search` | Search/browse StockX products |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-stockx) for account setup, the API operation reference, and release history.
