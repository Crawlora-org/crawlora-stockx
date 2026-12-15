use crawlora_stockx::{Client, ModelStockxSearchResponseDoc, StockxSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .stockx
        .search(StockxSearchParams {
            category: Some("sneakers".to_owned()),
            query: Some("Jordan 1".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelStockxSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
