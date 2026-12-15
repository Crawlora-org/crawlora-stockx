require "json"
require "net/http"
require "uri"

module Crawlora
  module Stockx
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"stockx-brands": {"bodyParam": null, "bodyRequired": false, "id": "stockx-brands", "method": "GET", "params": [], "path": "/stockx/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "stockx-categories": {"bodyParam": null, "bodyRequired": false, "id": "stockx-categories", "method": "GET", "params": [], "path": "/stockx/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "stockx-product": {"bodyParam": null, "bodyRequired": false, "id": "stockx-product", "method": "GET", "params": [{"description": "StockX product URL slug (the urlKey), the path segment of a https://stockx.com/{slug} product page", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "air-jordan-5-retro-black-university-blue-2026"}], "path": "/stockx/product/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "stockx-releases": {"bodyParam": null, "bodyRequired": false, "id": "stockx-releases", "method": "GET", "params": [{"description": "Only include releases on or after this date (YYYY-MM-DD, UTC). Defaults to today", "in": "query", "name": "from", "type": "string", "x-example": "2026-08-04"}, {"description": "1-indexed result page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 20, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/stockx/releases", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "stockx-search": {"bodyParam": null, "bodyRequired": false, "id": "stockx-search", "method": "GET", "params": [{"description": "StockX top-level category", "enum": ["sneakers", "shoes", "apparel", "accessories", "collectibles", "trading-cards", "electronics"], "in": "query", "name": "category", "required": true, "type": "string", "x-example": "sneakers"}, {"description": "Free-text keyword search within the category, e.g. a model name or colorway", "in": "query", "name": "query", "type": "string", "x-example": "jordan 5"}, {"description": "Filter by gender, comma-separated for multiple values", "enum": ["men", "women", "kids", "unisex"], "in": "query", "name": "gender", "type": "string", "x-example": "men"}, {"description": "Filter by one or more brand slugs, comma-separated, e.g. jordan,nike", "in": "query", "name": "brand", "type": "string", "x-example": "jordan,nike"}, {"description": "Filter by a single model slug, e.g. air-force-1. Requires exactly one value in brand", "in": "query", "name": "model", "type": "string", "x-example": "air-force-1"}, {"description": "Filter by color, comma-separated for multiple values", "enum": ["white", "black", "multi", "blue", "grey", "pink", "red", "brown", "yellow", "green", "purple", "orange"], "in": "query", "name": "color", "type": "string", "x-example": "black"}, {"description": "Filter by shoe height, comma-separated for multiple values", "enum": ["low", "mid", "high"], "in": "query", "name": "shoe_height", "type": "string", "x-example": "low"}, {"description": "Filter by activity, comma-separated for multiple values", "enum": ["basketball", "football", "golf", "hiking", "running", "skateboarding", "soccer"], "in": "query", "name": "activity", "type": "string", "x-example": "basketball"}, {"description": "Only include products with at least one active ask", "in": "query", "name": "available_now", "type": "boolean", "x-example": false}, {"description": "Only include products with StockX Xpress Ship availability", "in": "query", "name": "xpress_ship", "type": "boolean", "x-example": false}, {"description": "Only include products currently trading below original retail price", "in": "query", "name": "below_retail", "type": "boolean", "x-example": false}, {"description": "Result sort order, defaults to featured", "enum": ["featured", "most-active"], "in": "query", "name": "sort", "type": "string", "x-example": "featured"}, {"description": "1-indexed result page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 20, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/stockx/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sneakers", "shoes", "apparel", "accessories", "collectibles", "trading-cards", "electronics"], "in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"enum": ["men", "women", "kids", "unisex"], "in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "brand", "type": "string"}, {"in": "query", "name": "model", "type": "string"}, {"enum": ["white", "black", "multi", "blue", "grey", "pink", "red", "brown", "yellow", "green", "purple", "orange"], "in": "query", "name": "color", "type": "string"}, {"enum": ["low", "mid", "high"], "in": "query", "name": "shoe_height", "type": "string"}, {"enum": ["basketball", "football", "golf", "hiking", "running", "skateboarding", "soccer"], "in": "query", "name": "activity", "type": "string"}, {"in": "query", "name": "available_now", "type": "boolean"}, {"in": "query", "name": "xpress_ship", "type": "boolean"}, {"in": "query", "name": "below_retail", "type": "boolean"}, {"enum": ["featured", "most-active"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["stockx-brands", "stockx-categories", "stockx-product", "stockx-releases", "stockx-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-stockx-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stockx-brands', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stockx-categories', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stockx-product', params, response_type: response_type)
      end
      define_method('releases') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stockx-releases', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('stockx-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
