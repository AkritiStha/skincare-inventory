# Read products.txt, store in a list of dictionaries, and display with selling price
def read_products():
    products = []
    try:
        with open("products.txt", "r") as file:
            for line in file:
                # Split line into components
                name, brand, quantity, cost_price, country = line.strip().split(", ")
                # Create dictionary for the product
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
        print("Error: products.txt not found.")
        return []
    except ValueError:
        print("Error: Invalid data format in products.txt.")
        return []

def display_products(products):
    if not products:
        print("No products available.")
        return
    print("\nAvailable Products:")
    print("-" * 90)
    print(f"{'Name':<20} {'Brand':<15} {'Quantity':<10} {'Selling Price':<15} {'Country':<10}")
    print("-" * 90)
    for product in products:
        print(f"{product['name']:<20} {product['brand']:<15} {product['quantity']:<10} {product['selling_price']:<15.2f} {product['country']:<10}")

# Main execution
products = read_products()
display_products(products)