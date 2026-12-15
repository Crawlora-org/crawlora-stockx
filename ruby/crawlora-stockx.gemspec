require_relative "lib/crawlora/stockx/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-stockx"
  spec.version = Crawlora::Stockx::VERSION
  spec.summary = "StockX API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted StockX API. Access product search, details, brands, categories, and releases. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=stockx-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-stockx", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-stockx/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
