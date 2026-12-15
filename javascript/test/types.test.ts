import { StockXClient } from "../src/index.js";

const client = new StockXClient({ apiKey: "test-key" });
void client.product({"slug": "sample"});
void client.request("stockx-product", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("stockx-product", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("stockx-product", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.product({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("stockx-product", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("stockx-product", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("stockx-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.product();
