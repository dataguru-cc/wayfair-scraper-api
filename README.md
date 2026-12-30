# Wayfair Scraper API

Scrape Wayfair with a JSON API. This repo has working Python examples for DataGuru's Wayfair scraper APIs: Wayfair Product Details and Wayfair Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0032 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Wayfair APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Wayfair Product Details](#wayfair-product-details) | Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability. | $0.0032 | [https://dataguru.cc/apis/wayfair-product-details/](https://dataguru.cc/apis/wayfair-product-details/) |
| [Wayfair Product Search](#wayfair-product-search) | Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings, review counts, images, and delivery details. | $0.0032 | [https://dataguru.cc/apis/wayfair-product-search/](https://dataguru.cc/apis/wayfair-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/wayfair-scraper-api.git
cd wayfair-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py wayfair-product-details
```

## Examples

Every example covers all 2 Wayfair APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O wayfair.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Wayfair Product Details

Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability.

- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/details`
- Price: $0.0032 per successful request ($3.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/wayfair-product-details/
- Documentation: https://dataguru.cc/documentation/wayfair-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Wayfair product URL (e.g. https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html). |

**Response fields:** `product_id`, `title`, `brand`, `collection`, `url`, `part_number`, `description`, `features`, `price`, `rating`, `availability`, `selected_options`, `images`, `categories`, `dimensions`, `specifications`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wayfair/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_id": "W110562316",
  "title": "Oliver 3-Person Sofa",
  "brand": "Ebern Designs",
  "collection": "Oliver",
  "url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-3-person-sofa-w110562316.html",
  "part_number": null,
  "description": "This three-seat sofa is sized for apartment and condo living rooms, home offices, and guest rooms, with a footprint that leaves walking space around it. It's crafted with a solid and engineered wood frame, while its base features a mix of wood and metal for support. Seat cushions use high-density foam with a medium-firm, supportive feel that holds its shape during daily use. The cushions are…",
  "features": [
    "Square arms frame the seating area for a tailored look",
    "Loose back cushions allow for easy fluffing and adjustments",
    "Multiple cushion seats create distinct seating spaces across the frame",
    "High-density foam cushioning provides support while relaxing",
    "Spot clean with a dry cloth or solvent-based cleaner"
  ],
  "price": {
    "current_price": 479.99,
    "regular_price": 699.99,
    "discount": "31% Off",
    "currency": "USD"
  },
  "rating": {
    "average_rating": 4.4,
    "review_count": 2706
  },
  "availability": {
    "in_stock": true,
    "status": "IN_STOCK",
    "message": "604 Left in Stock",
    "delivery": "FREE 3-Day Delivery",
    "delivery_estimate": "Get it by Fri, Dec 18"
  },
  "selected_options": [
    "Gray Polyester"
  ],
  "images": [
    "https://assets.wfcdn.com/im/98493380/resize-h1200-w1200%5Ecompr-r85/2733/273390357/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/19005758/resize-h1200-w1200%5Ecompr-r85/3900/390010907/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/12242076/resize-h96-w96%5Ecompr-r65/2830/283078829/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/76756818/resize-h96-w96%5Ecompr-r65/2830/283079196/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/87388232/resize-h600-w600%5Ecompr-r85/3900/390010686/default_name.jpg"
  ],
  "categories": [
    "Furniture",
    "Living Room Furniture",
    "Sofas"
  ],
  "dimensions": {
    "Seat": "18.5'' H X 24.8'' W X 21.6'' D",
    "Overall Dimensions": "32.7'' H X 89'' W X 35'' D",
    "Back Height - Seat to Top of Back": "18'' H",
    "Overall Product Weight": "114.64 lb."
  },
  "specifications": {
    "warranty": {
      "Warranty": "Limited Warranty",
      "Warranty Length": "90 Days",
      "Commercial Warranty": "Yes",
      "Commercial Warranty Length": "90 Days"
    },
    "assembly": {
      "Assembly": "Partially Assembled - All Tools Included"
    },
    "details": {
      "Product Type": "Sofa",
      "Arm Type": "Square Arms",
      "Upholstery Color": "Gray",
      "Leg Color / Finish": "Black",
      "Upholstery Material": "Polyester",
      "Fill Material": "Foam",
      "Frame Material": "Solid + Manufactured Wood",
      "Leg Material": "Wood, Metal",
      "Overall Shape": "Standard",
      "Adjustability Features": "Removable",
      "Construction Features": "Multiple Cushion Seat, Loose Back",
      "Cushion Construction": "Foam",
      "General Features": "Breathable",
      "Removable Components": "Back Cushion, Cushion Cover",
      "Durability": "Scratch Resistant",
      "Seating Capacity": "3",
      "Weight Capacity": "700 lb.",
      "Imported Product": "Yes",
      "Imported": "Yes",
      "Wayfair Verified": "Yes"
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Wayfair Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Wayfair Product Search

Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings, review counts, images, and delivery details.

- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/search`
- Price: $0.0032 per successful request ($3.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/wayfair-product-search/
- Documentation: https://dataguru.cc/documentation/wayfair-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 48). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "blue velvet armchair" |

**Response fields:** `query`, `total_results`, `returned_results`, `matched_category`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wayfair/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "blue velvet armchair"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "sofa",
  "total_results": 240247,
  "returned_results": 24,
  "matched_category": "Sofas & Couches",
  "results": [
    {
      "product_id": "W009315804",
      "title": "Perdue 81.5\" Velvet Square Arm Convertible Sofa",
      "brand": "Mercury Row®",
      "url": "https://www.wayfair.com/furniture/pdp/mercury-row-perdue-815-velvet-square-arm-convertible-sofa-w009315804.html",
      "price": {
        "current_price": 359.99,
        "regular_price": 659.99,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.41,
        "review_count": 25752
      },
      "image": "https://assets.wfcdn.com/im/38717734/resize-h400-w400%5Ecompr-r85/2751/275148167/Perdue+81.5%22+Velvet+Square+Arm+Convertible+Sofa.jpg",
      "badge": "Sale",
      "options": "7 Colors",
      "shipping": "FREE 1-Day Delivery",
      "delivery_estimate": "Get it Tomorrow",
      "stock_message": "311 Left in Stock",
      "sponsored": false
    },
    {
      "product_id": "W110562316",
      "title": "Oliver 3-Person Sofa",
      "brand": "Ebern Designs",
      "url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-3-person-sofa-w110562316.html",
      "price": {
        "current_price": 479.99,
        "regular_price": 699.99,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.4,
        "review_count": 2706
      },
      "image": "https://assets.wfcdn.com/im/49910830/resize-h400-w400%5Ecompr-r85/2733/273390357/Oliver+3-Person+Sofa.jpg",
      "badge": "Holiday Deal Week",
      "options": "15 Colors",
      "shipping": "FREE 3-Day Delivery",
      "delivery_estimate": "Get it by Fri, Dec 18",
      "stock_message": "604 Left in Stock",
      "sponsored": false
    },
    {
      "product_id": "W004081673",
      "title": "Bridgeview Leather Mid Century Modern Upholstered Square Arm Sofa or Loveseat",
      "brand": "George Oliver",
      "url": "https://www.wayfair.com/furniture/pdp/george-oliver-bridgeview-leather-mid-century-modern-upholstered-square-arm-sofa-or-loveseat-w004081673.html",
      "price": {
        "current_price": 359.99,
        "regular_price": 699.0,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.31,
        "review_count": 1590
      },
      "image": "https://assets.wfcdn.com/im/05583791/resize-h400-w400%5Ecompr-r85/4242/424223157/Bridgeview+Leather+Mid+Century+Modern+Upholstered+Square+Arm+Sofa+or+Loveseat.jpg",
      "badge": "Holiday Deal Week",
      "options": "9 Colors, 2 Sizes",
      "shipping": "FREE 2-Day Delivery",
      "delivery_estimate": "Get it by Thu, Dec 17",
      "stock_message": "336 Left in Stock",
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Wayfair Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
