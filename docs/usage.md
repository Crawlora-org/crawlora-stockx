# StockX API endpoint reference and client usage

This reference lists all 5 public StockX API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/stockx`, `crawlora-stockx`, and `crawlora-stockx` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape StockX locally; Crawlora is independent from and not endorsed by StockX or its owners.

The package tracks the public API contract revision `sha256:c6c9aadfde1c22ffb09711b50398ede6e8034c1ff555b23e601317990b916d29` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `stockx`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brands` | `brands` | `stockx.brands` | `GET /stockx/brands` | — | Get StockX brand catalog |
| `categories` | `categories` | `stockx.categories` | `GET /stockx/categories` | — | Get StockX category/subcategory taxonomy |
| `product` | `product` | `stockx.product` | `GET /stockx/product/{slug}` | `slug` (path, required) | Get StockX product detail |
| `releases` | `releases` | `stockx.releases` | `GET /stockx/releases` | `from` (query, optional), `page` (query, optional), `limit` (query, optional) | Get StockX upcoming release calendar |
| `search` | `search` | `stockx.search` | `GET /stockx/search` | `category` (query, required; values: `sneakers`, `shoes`, `apparel`, `accessories`, `collectibles`, `trading-cards`, `electronics`), `query` (query, optional), `gender` (query, optional; values: `men`, `women`, `kids`, `unisex`), `brand` (query, optional), `model` (query, optional), `color` (query, optional; values: `white`, `black`, `multi`, `blue`, `grey`, `pink`, `red`, `brown`, `yellow`, `green`, `purple`, `orange`), `shoe_height` (query, optional; values: `low`, `mid`, `high`), `activity` (query, optional; values: `basketball`, `football`, `golf`, `hiking`, `running`, `skateboarding`, `soccer`), `available_now` (query, optional), `xpress_ship` (query, optional), `below_retail` (query, optional), `sort` (query, optional; values: `featured`, `most-active`), `page` (query, optional), `limit` (query, optional) | Search/browse StockX products |

## Client forms

- JavaScript: import `StockXClient` (also exported as `Client`) from `@crawlora-org/stockx`; use `new StockXClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `StockXClient` (also exported as `Client`) from `crawlora_stockx`; use `with StockXClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncStockXClient`, used with `async with` and `await`.
- Rust: add `crawlora-stockx` with Cargo; import `Client` and the generated operation parameter struct, then call `client.stockx.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-stockx/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
