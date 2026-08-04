









import requests

OPENFOODFACTS_URL = "https://world.openfoodfacts.org/api/v2/product/{}.json"

def fetch_product_by_barcode(barcode):
    """Fetches product details from OpenFoodFacts API using a barcode."""
    try:
        response = requests.get(
            OPENFOODFACTS_URL.format(barcode),
            headers={"User-Agent": "InventorySystem/1.0"},
            timeout=5
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == 1:
                product = data.get("product", {})
                return {
                    "product_name": product.get("product_name", "Unknown Product"),
                    "brand": product.get("brands", "Unknown Brand"),
                    "ingredients": product.get("ingredients_text", "N/A"),
                    "categories": product.get("categories", "N/A")
                }
        return None
    except requests.RequestException:
        return None