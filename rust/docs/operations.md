# Crawlora StockX Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| stockx | `stockx.brands` | `stockx-brands` | `GET /stockx/brands` | none | `ApiKeyAuth` | `StockxBrandsResponse` |  |
| stockx | `stockx.categories` | `stockx-categories` | `GET /stockx/categories` | none | `ApiKeyAuth` | `StockxCategoriesResponse` |  |
| stockx | `stockx.product` | `stockx-product` | `GET /stockx/product/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `StockxProductResponse` |  |
| stockx | `stockx.releases` | `stockx-releases` | `GET /stockx/releases` | `from` (query String)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `StockxReleasesResponse` |  |
| stockx | `stockx.search` | `stockx-search` | `GET /stockx/search` | `category` (query String enum{sneakers, shoes, apparel, accessories, collectibles, trading-cards, electronics} required)<br>`query` (query String)<br>`gender` (query String enum{men, women, kids, unisex})<br>`brand` (query String)<br>`model` (query String)<br>`color` (query String enum{white, black, multi, blue, grey, pink, red, brown, yellow, green, purple, orange})<br>`shoe_height` (query String enum{low, mid, high})<br>`activity` (query String enum{basketball, football, golf, hiking, running, skateboarding, soccer})<br>`available_now` (query bool)<br>`xpress_ship` (query bool)<br>`below_retail` (query bool)<br>`sort` (query String enum{featured, most-active})<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `StockxSearchResponse` |  |
