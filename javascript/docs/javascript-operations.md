# Crawlora StockX JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stockx | `stockx.brands` | `stockx-brands` | `GET /stockx/brands` | none | `ApiKeyAuth` | `StockxBrandsResponse` |  |
| stockx | `stockx.categories` | `stockx-categories` | `GET /stockx/categories` | none | `ApiKeyAuth` | `StockxCategoriesResponse` |  |
| stockx | `stockx.product` | `stockx-product` | `GET /stockx/product/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `StockxProductResponse` |  |
| stockx | `stockx.releases` | `stockx-releases` | `GET /stockx/releases` | `from` (query string)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `StockxReleasesResponse` |  |
| stockx | `stockx.search` | `stockx-search` | `GET /stockx/search` | `category` (query "sneakers" \| "shoes" \| "apparel" \| "accessories" \| "collectibles" \| "trading-cards" \| "electronics" required)<br>`query` (query string)<br>`gender` (query "men" \| "women" \| "kids" \| "unisex")<br>`brand` (query string)<br>`model` (query string)<br>`color` (query "white" \| "black" \| "multi" \| "blue" \| "grey" \| "pink" \| "red" \| "brown" \| "yellow" \| "green" \| "purple" \| "orange")<br>`shoe_height` (query "low" \| "mid" \| "high")<br>`activity` (query "basketball" \| "football" \| "golf" \| "hiking" \| "running" \| "skateboarding" \| "soccer")<br>`available_now` (query boolean)<br>`xpress_ship` (query boolean)<br>`below_retail` (query boolean)<br>`sort` (query "featured" \| "most-active")<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `StockxSearchResponse` |  |
