"""Typed StockX client for the Crawlora hosted API."""

from .platform import StockXClient, AsyncStockXClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = StockXClient
AsyncClient = AsyncStockXClient
__version__ = '0.1.0'
DISPLAY_NAME = 'StockX'
PLATFORM = 'stockx'
CONTRACT_REVISION = 'sha256:c6c9aadfde1c22ffb09711b50398ede6e8034c1ff555b23e601317990b916d29'

__all__ = [
    "StockXClient", "AsyncStockXClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
