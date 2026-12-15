from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelStockxSearchResponseDoc = TypedDict('ModelStockxSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStockxSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStockxSearchResponse = TypedDict('ModelStockxSearchResponse', {
    'category': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelStockxProductSummary]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelStockxProductSummary = TypedDict('ModelStockxProductSummary', {
    'brand': NotRequired[str],
    'gender': NotRequired[str],
    'highest_bid': NotRequired[int],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'last_sale': NotRequired[int],
    'lowest_ask': NotRequired[int],
    'model': NotRequired[str],
    'product_category': NotRequired[str],
    'release_date': NotRequired[str],
    'title': NotRequired[str],
    'url_key': NotRequired[str],
}, total=False)

ModelStockxReleasesResponseDoc = TypedDict('ModelStockxReleasesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStockxReleaseCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStockxReleaseCalendarResponse = TypedDict('ModelStockxReleaseCalendarResponse', {
    'from': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'releases': NotRequired[list[ModelStockxProductSummary]],
    'total_count': NotRequired[int],
}, total=False)

ModelStockxProductResponseDoc = TypedDict('ModelStockxProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStockxProductDetail],
    'msg': NotRequired[str],
}, total=False)

ModelStockxProductDetail = TypedDict('ModelStockxProductDetail', {
    'badges': NotRequired[list[ModelStockxBadge]],
    'brand': NotRequired[str],
    'colorway': NotRequired[str],
    'description': NotRequired[str],
    'gender': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'listings': NotRequired[list[ModelStockxListing]],
    'market': NotRequired[ModelStockxMarketData],
    'model': NotRequired[str],
    'primary_category': NotRequired[str],
    'primary_title': NotRequired[str],
    'product_category': NotRequired[str],
    'related_products': NotRequired[list[ModelStockxProductSummary]],
    'release_date': NotRequired[str],
    'retail_price': NotRequired[str],
    'secondary_title': NotRequired[str],
    'source_url': NotRequired[str],
    'style_id': NotRequired[str],
    'title': NotRequired[str],
    'traits': NotRequired[list[ModelStockxProductTrait]],
    'url_key': NotRequired[str],
}, total=False)

ModelStockxProductTrait = TypedDict('ModelStockxProductTrait', {
    'format': NotRequired[str],
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelStockxMarketData = TypedDict('ModelStockxMarketData', {
    'annual_average_price': NotRequired[int],
    'annual_sales_count': NotRequired[int],
    'ask_service_levels': NotRequired[dict[str, ModelStockxAskServiceLevel]],
    'highest_bid': NotRequired[int],
    'last_90_days_average_price': NotRequired[int],
    'last_90_days_sales_count': NotRequired[int],
    'last_sale': NotRequired[int],
    'lowest_ask': NotRequired[int],
    'number_of_asks': NotRequired[int],
    'number_of_bids': NotRequired[int],
    'sales_last_72_hours': NotRequired[int],
}, total=False)

ModelStockxAskServiceLevel = TypedDict('ModelStockxAskServiceLevel', {
    'count': NotRequired[int],
    'inventory_type': NotRequired[str],
    'lowest_ask': NotRequired[int],
}, total=False)

ModelStockxListing = TypedDict('ModelStockxListing', {
    'condition': NotRequired[str],
    'condition_alias': NotRequired[str],
    'condition_description': NotRequired[str],
    'image_url': NotRequired[str],
    'price': NotRequired[int],
    'size': NotRequired[str],
    'size_descriptor': NotRequired[str],
}, total=False)

ModelStockxBadge = TypedDict('ModelStockxBadge', {
    'id': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelStockxCategoriesResponseDoc = TypedDict('ModelStockxCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStockxCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStockxCategoriesResponse = TypedDict('ModelStockxCategoriesResponse', {
    'categories': NotRequired[list[ModelStockxCategory]],
}, total=False)

ModelStockxCategory = TypedDict('ModelStockxCategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'subcategories': NotRequired[list[ModelStockxSubcategory]],
}, total=False)

ModelStockxSubcategory = TypedDict('ModelStockxSubcategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelStockxBrandsResponseDoc = TypedDict('ModelStockxBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStockxBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStockxBrandsResponse = TypedDict('ModelStockxBrandsResponse', {
    'brands': NotRequired[list[ModelStockxBrand]],
    'total_count': NotRequired[int],
}, total=False)

ModelStockxBrand = TypedDict('ModelStockxBrand', {
    'group': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

StockxBrandsResponse = ModelStockxBrandsResponseDoc
StockxBrandsParams = TypedDict('StockxBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

StockxCategoriesResponse = ModelStockxCategoriesResponseDoc
StockxCategoriesParams = TypedDict('StockxCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

StockxProductResponse = ModelStockxProductResponseDoc
StockxProductParams = TypedDict('StockxProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

StockxReleasesResponse = ModelStockxReleasesResponseDoc
StockxReleasesParams = TypedDict('StockxReleasesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'from': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxSearchResponse = ModelStockxSearchResponseDoc
StockxSearchParams = TypedDict('StockxSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[Literal['sneakers', 'shoes', 'apparel', 'accessories', 'collectibles', 'trading-cards', 'electronics']],
    'query': NotRequired[str],
    'gender': NotRequired[Literal['men', 'women', 'kids', 'unisex']],
    'brand': NotRequired[str],
    'model': NotRequired[str],
    'color': NotRequired[Literal['white', 'black', 'multi', 'blue', 'grey', 'pink', 'red', 'brown', 'yellow', 'green', 'purple', 'orange']],
    'shoe_height': NotRequired[Literal['low', 'mid', 'high']],
    'activity': NotRequired[Literal['basketball', 'football', 'golf', 'hiking', 'running', 'skateboarding', 'soccer']],
    'available_now': NotRequired[bool],
    'xpress_ship': NotRequired[bool],
    'below_retail': NotRequired[bool],
    'sort': NotRequired[Literal['featured', 'most-active']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

class StockxGroup:
    @overload
    def brands(self, **params: Unpack[StockxBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[StockxBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[StockxBrandsDefaultParams]) -> StockxBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesDefaultParams]) -> StockxCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[StockxProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[StockxProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[StockxProductDefaultParams]) -> StockxProductResponse: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesTextResponseParams]) -> str: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesDefaultParams]) -> StockxReleasesResponse: ...
    @overload
    def search(self, **params: Unpack[StockxSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[StockxSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[StockxSearchDefaultParams]) -> StockxSearchResponse: ...

OperationId = Literal[
    'stockx-brands',
    'stockx-categories',
    'stockx-product',
    'stockx-releases',
    'stockx-search',
]

class CrawloraClient:
    stockx: StockxGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stockx-brands'],
        params: StockxBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stockx-categories'],
        params: StockxCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stockx-product'],
        params: StockxProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stockx-releases'],
        params: StockxReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxReleasesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['stockx-search'],
        params: StockxSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['stockx-brands'],
        params: StockxBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stockx-categories'],
        params: StockxCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stockx-product'],
        params: StockxProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stockx-releases'],
        params: StockxReleasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxReleasesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['stockx-search'],
        params: StockxSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StockxSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class StockXClient(CrawloraClient):
    def __enter__(self) -> StockXClient: ...
    @overload
    def brands(self, **params: Unpack[StockxBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[StockxBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[StockxBrandsDefaultParams]) -> StockxBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[StockxCategoriesDefaultParams]) -> StockxCategoriesResponse: ...
    @overload
    def product(self, **params: Unpack[StockxProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[StockxProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[StockxProductDefaultParams]) -> StockxProductResponse: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesStreamParams]) -> BinaryIO: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesTextResponseParams]) -> str: ...
    @overload
    def releases(self, **params: Unpack[StockxReleasesDefaultParams]) -> StockxReleasesResponse: ...
    @overload
    def search(self, **params: Unpack[StockxSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[StockxSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[StockxSearchDefaultParams]) -> StockxSearchResponse: ...

class AsyncStockXClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncStockXClient: ...
    stockx: _AsyncStockxGroup
    @overload
    async def brands(self, **params: Unpack[StockxBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[StockxBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[StockxBrandsDefaultParams]) -> StockxBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesDefaultParams]) -> StockxCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[StockxProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[StockxProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[StockxProductDefaultParams]) -> StockxProductResponse: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesTextResponseParams]) -> str: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesDefaultParams]) -> StockxReleasesResponse: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchDefaultParams]) -> StockxSearchResponse: ...

class _AsyncStockxGroup:
    @overload
    async def brands(self, **params: Unpack[StockxBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[StockxBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[StockxBrandsDefaultParams]) -> StockxBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[StockxCategoriesDefaultParams]) -> StockxCategoriesResponse: ...
    @overload
    async def product(self, **params: Unpack[StockxProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[StockxProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[StockxProductDefaultParams]) -> StockxProductResponse: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesStreamParams]) -> BinaryIO: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesTextResponseParams]) -> str: ...
    @overload
    async def releases(self, **params: Unpack[StockxReleasesDefaultParams]) -> StockxReleasesResponse: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[StockxSearchDefaultParams]) -> StockxSearchResponse: ...

StockxBrandsDefaultParams = TypedDict('StockxBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

StockxBrandsTextResponseParams = TypedDict('StockxBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

StockxBrandsStreamParams = TypedDict('StockxBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

StockxCategoriesDefaultParams = TypedDict('StockxCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

StockxCategoriesTextResponseParams = TypedDict('StockxCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

StockxCategoriesStreamParams = TypedDict('StockxCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

StockxProductDefaultParams = TypedDict('StockxProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

StockxProductTextResponseParams = TypedDict('StockxProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

StockxProductStreamParams = TypedDict('StockxProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

StockxReleasesDefaultParams = TypedDict('StockxReleasesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'from': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxReleasesTextResponseParams = TypedDict('StockxReleasesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'from': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxReleasesStreamParams = TypedDict('StockxReleasesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'from': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxSearchDefaultParams = TypedDict('StockxSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[Literal['sneakers', 'shoes', 'apparel', 'accessories', 'collectibles', 'trading-cards', 'electronics']],
    'query': NotRequired[str],
    'gender': NotRequired[Literal['men', 'women', 'kids', 'unisex']],
    'brand': NotRequired[str],
    'model': NotRequired[str],
    'color': NotRequired[Literal['white', 'black', 'multi', 'blue', 'grey', 'pink', 'red', 'brown', 'yellow', 'green', 'purple', 'orange']],
    'shoe_height': NotRequired[Literal['low', 'mid', 'high']],
    'activity': NotRequired[Literal['basketball', 'football', 'golf', 'hiking', 'running', 'skateboarding', 'soccer']],
    'available_now': NotRequired[bool],
    'xpress_ship': NotRequired[bool],
    'below_retail': NotRequired[bool],
    'sort': NotRequired[Literal['featured', 'most-active']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxSearchTextResponseParams = TypedDict('StockxSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[Literal['sneakers', 'shoes', 'apparel', 'accessories', 'collectibles', 'trading-cards', 'electronics']],
    'query': NotRequired[str],
    'gender': NotRequired[Literal['men', 'women', 'kids', 'unisex']],
    'brand': NotRequired[str],
    'model': NotRequired[str],
    'color': NotRequired[Literal['white', 'black', 'multi', 'blue', 'grey', 'pink', 'red', 'brown', 'yellow', 'green', 'purple', 'orange']],
    'shoe_height': NotRequired[Literal['low', 'mid', 'high']],
    'activity': NotRequired[Literal['basketball', 'football', 'golf', 'hiking', 'running', 'skateboarding', 'soccer']],
    'available_now': NotRequired[bool],
    'xpress_ship': NotRequired[bool],
    'below_retail': NotRequired[bool],
    'sort': NotRequired[Literal['featured', 'most-active']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

StockxSearchStreamParams = TypedDict('StockxSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[Literal['sneakers', 'shoes', 'apparel', 'accessories', 'collectibles', 'trading-cards', 'electronics']],
    'query': NotRequired[str],
    'gender': NotRequired[Literal['men', 'women', 'kids', 'unisex']],
    'brand': NotRequired[str],
    'model': NotRequired[str],
    'color': NotRequired[Literal['white', 'black', 'multi', 'blue', 'grey', 'pink', 'red', 'brown', 'yellow', 'green', 'purple', 'orange']],
    'shoe_height': NotRequired[Literal['low', 'mid', 'high']],
    'activity': NotRequired[Literal['basketball', 'football', 'golf', 'hiking', 'running', 'skateboarding', 'soccer']],
    'available_now': NotRequired[bool],
    'xpress_ship': NotRequired[bool],
    'below_retail': NotRequired[bool],
    'sort': NotRequired[Literal['featured', 'most-active']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)
