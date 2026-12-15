import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class StockXClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-stockx-js/0.1.0" });
    this["brands"] = (...args) => this.request("stockx-brands", ...args);
    this["categories"] = (...args) => this.request("stockx-categories", ...args);
    this["product"] = (...args) => this.request("stockx-product", ...args);
    this["releases"] = (...args) => this.request("stockx-releases", ...args);
    this["search"] = (...args) => this.request("stockx-search", ...args);
  }
}

export { StockXClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default StockXClient;
