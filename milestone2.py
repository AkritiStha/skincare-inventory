import datetime

# Read products from file and store in a list of dictionaries
def read_products():
    products = []
    try:
        with open("products.txt", "r") as file:
            for line in file:
                name, brand, quantity, cost_price, country = line.strip().split(", ")
                product = {
                    "name": name,
                    "brand": brand,
                    "quantity": int(quantity),
                    "cost_price": float(cost_price),
                    "country": country,
                    "selling_price": float(cost_price) * 3  # 200% markup
                }
                products.append(product)
        return products
    except FileNotFoundError:
        print("❌ Error: products.txt not found.")
        return []
    except ValueError:
        print("❌ Error: Invalid data format in products.txt.")
        return []

# Save updated products back to file
def save_products(products):
    with open("products.txt", "w") as file:
        for p in products:
            line = f"{p['name']}, {p['brand']}, {p['quantity']}, {int(p['cost_price'])}, {p['country']}\n"
            file.write(line)

# Display product list
def display_products(products):
    if not products:
        print("No products available.")
        return
    print("\nAvailable Products:")
    print("-" * 90)
    print(f"{'Name':<20} {'Brand':<15} {'Quantity':<10} {'Selling Price':<15} {'Country':<10}")
    print("-" * 90)
    for p in products:
        print(f"{p['name']:<20} {p['brand']:<15} {p['quantity']:<10} {p['selling_price']:<15.2f} {p['country']:<10}")

# Generate invoice for sell
def generate_customer_invoice(customer_name, items, total_price):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"sell_invoice_{customer_name}_{timestamp}.txt"
    with open(filename, "w") as file:
        file.write(f"Customer Name: {customer_name}\nDate: {timestamp}\n\nItems Sold:\n")
        for item in items:
            file.write(f"- {item['name']} ({item['brand']}): {item['paid_qty']} paid + {item['free_qty']} free = {item['total_qty']} total @ Rs. {item['price']:.2f}\n")
        file.write(f"\nTotal Amount (excluding free items): Rs. {total_price:.2f}")
    print(f"\n✅ Sell invoice saved as: {filename}")

# Generate invoice for purchase
def generate_vendor_invoice(vendor_name, items, total_cost):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"purchase_invoice_{vendor_name}_{timestamp}.txt"
    with open(filename, "w") as file:
        file.write(f"Vendor Name: {vendor_name}\nDate: {timestamp}\n\nItems Purchased:\n")
        for item in items:
            file.write(f"- {item['name']} ({item['brand']}): {item['qty']} units @ Rs. {item['price']:.2f}\n")
        file.write(f"\nTotal Cost: Rs. {total_cost:.2f}")
    print(f"\n✅ Purchase invoice saved as: {filename}")

# Handle sell flow
def handle_sell(products):
    customer_name = input("\nEnter customer name: ").strip()
    cart = []
    total_price = 0

    while True:
        display_products(products)
        print("Type product name to sell or 'done' to finish.")
        product_name = input("Product name: ").strip()

        if product_name.lower() == "done":
            break

        product = next((p for p in products if product_name.lower() in p["name"].lower()), None)
        if not product:
            print("❌ Product not found.")
            continue

        try:
            qty = int(input("Enter quantity to sell: "))
        except ValueError:
            print("❌ Invalid quantity.")
            continue

        free_qty = qty // 3
        total_qty = qty + free_qty

        if total_qty > product["quantity"]:
            print("❌ Not enough stock.")
            continue

        product["quantity"] -= total_qty
        line_total = qty * product["selling_price"]
        total_price += line_total

        cart.append({
            "name": product["name"],
            "brand": product["brand"],
            "paid_qty": qty,
            "free_qty": free_qty,
            "total_qty": total_qty,
            "price": product["selling_price"]
        })

    if cart:
        generate_customer_invoice(customer_name, cart, total_price)
        save_products(products)
    else:
        print("No items sold.")

# Handle purchase flow
def handle_purchase(products):
    vendor_name = input("\nEnter vendor name: ").strip()
    purchase_items = []
    total_cost = 0

    while True:
        display_products(products)
        print("Type product name to restock or 'done' to finish.")
        product_name = input("Product name: ").strip()

        if product_name.lower() == "done":
            break

        product = next((p for p in products if product_name.lower() in p["name"].lower()), None)
        if not product:
            print("❌ Product not found.")
            continue

        try:
            qty = int(input("Enter quantity to add: "))
            new_cost = float(input("Enter new cost price (or 0 to keep current): "))
        except ValueError:
            print("❌ Invalid input.")
            continue

        product["quantity"] += qty
        if new_cost > 0:
            product["cost_price"] = new_cost
            product["selling_price"] = new_cost * 3

        cost = qty * product["cost_price"]
        total_cost += cost

        purchase_items.append({
            "name": product["name"],
            "brand": product["brand"],
            "qty": qty,
            "price": product["cost_price"]
        })

    if purchase_items:
        generate_vendor_invoice(vendor_name, purchase_items, total_cost)
        save_products(products)
    else:
        print("No items restocked.")

# Main menu
def main():
    products = read_products()
    while True:
        print("\n🛍️ Welcome to WeCare Skin Care System")
        print("1. View Products")
        print("2. Sell to Customer")
        print("3. Purchase from Vendor")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            display_products(products)
        elif choice == "2":
            handle_sell(products)
        elif choice == "3":
            handle_purchase(products)
        elif choice == "4":
            print("👋 Thank you for using the system. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Run the program
main()
