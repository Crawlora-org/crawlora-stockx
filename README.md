# StockX clients for Crawlora

Official Crawlora client packages for the hosted StockX API. Access 5 API endpoints covering product search, details, brands, categories, and releases from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape StockX locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by StockX or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/stockx`](javascript/README.md)
- Python: [`crawlora-stockx`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-stockx`](go.mod)
- Ruby: [`crawlora-stockx`](ruby/README.md)
- Java: [`net.crawlora:crawlora-stockx:0.1.0`](java/README.md)
- PHP: [`crawlora/stockx`](php/README.md)
- Rust: [`crawlora-stockx`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public StockX API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/stockx/brands` | `stockx-brands` | Get StockX brand catalog |
| `GET` | `/stockx/categories` | `stockx-categories` | Get StockX category/subcategory taxonomy |
| `GET` | `/stockx/product/{slug}` | `stockx-product` | Get StockX product detail |
| `GET` | `/stockx/releases` | `stockx-releases` | Get StockX upcoming release calendar |
| `GET` | `/stockx/search` | `stockx-search` | Search/browse StockX products |

## License

MIT. See [LICENSE](LICENSE).
