from flask import Flask, jsonify, request
from external_api import fetch_product_by_barcode

app = Flask(__name__)

# Mock Database Array seeded with OpenFoodFacts structure format
inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brand": "Silk",
        "ingredients": "Filtered water, almonds, cane sugar, calcium carbonate",
        "quantity": 25,
        "price": 3.99,
        "barcode": "0041220000010"
    },
    {
        "id": 2,
        "product_name": "Dark Chocolate 70%",
        "brand": "Lindt",
        "ingredients": "Chocolate, sugar, cocoa butter, milkfat",
        "quantity": 50,
        "price": 2.49,
        "barcode": "0030469001111"
    }
]

next_id = 3

@app.route('/inventory', methods=['GET'])
def get_inventory():
    """Fetch all inventory items."""
    return jsonify(inventory), 200

@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """Fetch a single item by ID."""
    item = next((item for item in inventory if item["id"] == item_id), None)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route('/inventory', methods=['POST'])
def add_item():
    """Add a new item, enriching with OpenFoodFacts if barcode provided."""
    global next_id
    data = request.get_json() or {}

    if not data.get("product_name") or "quantity" not in data or "price" not in data:
        return jsonify({"error": "Missing required fields: product_name, quantity, price"}), 400

    barcode = data.get("barcode")
    external_data = {}
    if barcode:
        external_data = fetch_product_by_barcode(barcode) or {}

    new_item = {
        "id": next_id,
        "product_name": data.get("product_name"),
        "brand": external_data.get("brand", data.get("brand", "N/A")),
        "ingredients": external_data.get("ingredients", data.get("ingredients", "N/A")),
        "quantity": int(data.get("quantity")),
        "price": float(data.get("price")),
        "barcode": barcode or "N/A"
    }

    inventory.append(new_item)
    next_id += 1
    return jsonify(new_item), 201

@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    """Update price and/or stock quantity for an item."""
    item = next((item for item in inventory if item["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json() or {}
    if "price" in data:
        item["price"] = float(data["price"])
    if "quantity" in data:
        item["quantity"] = int(data["quantity"])

    return jsonify(item), 200

@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """Remove an item from inventory."""
    global inventory
    item = next((item for item in inventory if item["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory = [i for i in inventory if i["id"] != item_id]
    return jsonify({"message": f"Item {item_id} successfully deleted"}), 200

@app.route('/lookup/<barcode>', methods=['GET'])
def lookup_external(barcode):
    """Helper endpoint to query external OpenFoodFacts API directly."""
    details = fetch_product_by_barcode(barcode)
    if details:
        return jsonify(details), 200
    return jsonify({"error": "Product not found on OpenFoodFacts"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)