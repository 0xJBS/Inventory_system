import requests

BASE_URL = "http://127.0.0.1:5000"

def display_menu():
    print("\n--- INVENTORY MANAGEMENT CLI ---")
    print("1. View All Inventory")
    print("2. View Item by ID")
    print("3. Add New Item")
    print("4. Update Item Price/Stock")
    print("5. Delete Item")
    print("6. Lookup Product via OpenFoodFacts")
    print("7. Exit")

def run_cli():
    while True:
        display_menu()
        choice = input("\nSelect an option (1-7): ").strip()

        try:
            if choice == "1":
                res = requests.get(f"{BASE_URL}/inventory")
                print("\nInventory Items:", res.json())

            elif choice == "2":
                item_id = input("Enter Item ID: ").strip()
                res = requests.get(f"{BASE_URL}/inventory/{item_id}")
                print("\nResult:", res.json())

            elif choice == "3":
                name = input("Product Name: ").strip()
                qty = int(input("Quantity: ").strip())
                price = float(input("Price: ").strip())
                barcode = input("Barcode (optional, press Enter to skip): ").strip()
                payload = {"product_name": name, "quantity": qty, "price": price}
                if barcode:
                    payload["barcode"] = barcode
                res = requests.post(f"{BASE_URL}/inventory", json=payload)
                print("\nAdded:", res.json())

            elif choice == "4":
                item_id = input("Enter Item ID to update: ").strip()
                payload = {}
                price = input("New Price (press Enter to skip): ").strip()
                qty = input("New Quantity (press Enter to skip): ").strip()
                if price: payload["price"] = float(price)
                if qty: payload["quantity"] = int(qty)

                res = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=payload)
                print("\nUpdated Item:", res.json())

            elif choice == "5":
                item_id = input("Enter Item ID to delete: ").strip()
                res = requests.delete(f"{BASE_URL}/inventory/{item_id}")
                print("\nResult:", res.json())

            elif choice == "6":
                barcode = input("Enter Barcode to lookup: ").strip()
                res = requests.get(f"{BASE_URL}/lookup/{barcode}")
                print("\nExternal Product Info:", res.json())

            elif choice == "7":
                print("Exiting CLI...")
                break
            else:
                print("Invalid choice, please select 1-7.")
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to Flask API server. Ensure app.py is running.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    run_cli()