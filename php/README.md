# Crawlora StockX API client for PHP (`crawlora/stockx`)

This PHP package calls Crawlora's hosted StockX API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering product search, details, brands, categories, and releases. It does not call or scrape StockX directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-pricing)

## Install

```sh
composer require crawlora/stockx
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Stockx\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("stockx-search", ['category' => 'sneakers', 'query' => 'Jordan 1', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported StockX API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-stockx/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/stockx/brands` | `stockx-brands` | Get StockX brand catalog |
| `GET` | `/stockx/categories` | `stockx-categories` | Get StockX category/subcategory taxonomy |
| `GET` | `/stockx/product/{slug}` | `stockx-product` | Get StockX product detail |
| `GET` | `/stockx/releases` | `stockx-releases` | Get StockX upcoming release calendar |
| `GET` | `/stockx/search` | `stockx-search` | Search/browse StockX products |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-stockx). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-stockx/blob/main/docs/usage.md).
