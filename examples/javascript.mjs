import { StockXClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new StockXClient({ apiKey });

  const search = await client.search({ category: "sneakers", query: "Jordan 1", limit: 3 });
  console.log("search", search);
  const categories = await client.categories({  });
  console.log("categories", categories);
