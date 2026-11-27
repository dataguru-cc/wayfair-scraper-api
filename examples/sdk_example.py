"""Wayfair scraper API: DataGuru Python SDK example.

Runs DataGuru's Wayfair APIs and prints the JSON they return:
  - Wayfair Product Details: $0.0032 per successful request ($3.20 per 1,000)
  - Wayfair Product Search: $0.0032 per successful request ($3.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py wayfair-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def wayfair_product_details(dg):
    """Wayfair Product Details: Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability."""
    return dg.call(
        "wayfair-product-details",
        product_url="https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html",
    )


def wayfair_product_search(dg):
    """Wayfair Product Search: Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings, review counts, images, and delivery details."""
    return dg.call(
        "wayfair-product-search",
        query="blue velvet armchair",
    )


EXAMPLES = {
    "wayfair-product-details": wayfair_product_details,
    "wayfair-product-search": wayfair_product_search,
}
DEFAULT = ['wayfair-product-details', 'wayfair-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
