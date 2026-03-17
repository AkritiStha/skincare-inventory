import os
import datetime

# File paths
PRODUCTS_FILE = "products.txt"
SALES_DIR = "sales_invoices"
RESTOCK_DIR = "restock_invoices"

# Create directories if they don't exist
os.makedirs(SALES_DIR, exist_ok=True)
os.makedirs(RESTOCK_DIR, exist_ok=True)

def load_products():
    """Load products from the text file into a list of dictionaries."""
    products = []
    try:
        with open(PRODUCTS_FILE, 'r') as file:
            for line in file:
                if line.strip():
                    name, brand, stock, cost_price, origin = line.strip().split(', ')
                    products.append({
                        'name': name,
                        'brand': brand,
                        'stock': int(stock),
                        'cost_price': int(cost_price),
                        'selling_price': int(cost_price) * 2,  # 200% markup
                        'origin': origin
                    })
    except FileNotFoundError:
        print("Error: Products file not found. Creating a new one.")
        open(PRODUCTS_FILE, 'w').close()
    return products

def save_products(products):
    """Save the updated product list back to the file."""
    with open(PRODUCTS_FILE, 'w') as file:
        for product in products:
            file.write(
                f"{product['name']}, {product['brand']}, {product['stock']}, "
                f"{product['cost_price']}, {product['origin']}\n"
            )

def display_products(products):
    """Display available products in a readable format."""
    print("\nAvailable Products:")
    print("-------------------------------------------------------------")
    print(f"{'No.':<5}{'Product':<20}{'Brand':<15}{'Stock':<10}{'Price (₹)':<10}{'Origin':<10}")
    print("-------------------------------------------------------------")
    for idx, product in enumerate(products, 1):
        print(
            f"{idx:<5}{product['name']:<20}{product['brand']:<15}"
            f"{product['stock']:<10}{product['selling_price']:<10}{product['origin']:<10}"
        )
    print("-------------------------------------------------------------")

def generate_sale_invoice(customer_name, items, total_amount):
    """Generate a sales invoice and save it to a file."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{SALES_DIR}/sales_invoice_{timestamp}.txt"
    
    with open(filename, 'w') as file:
        file.write(f"Customer: {customer_name}\n")
        file.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("-------------------------------------------------\n")
        file.write(f"{'Product':<20}{'Brand':<15}{'Qty':<5}{'Free':<5}{'Price (₹)':<10}\n")
        file.write("-------------------------------------------------\n")
        for item in items:
            file.write(
                f"{item['name']:<20}{item['brand']:<15}"
                f"{item['quantity']:<5}{item['free']:<5}{item['price'] * item['quantity']:<10}\n"
            )
        file.write("-------------------------------------------------\n")
        file.write(f"Total Amount: ₹{total_amount}\n")
    
    print(f"\nInvoice generated: {filename}")

def generate_restock_invoice(vendor_name, items, total_amount):
    """Generate a restock invoice and save it to a file."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{RESTOCK_DIR}/restock_invoice_{timestamp}.txt"
    
    with open(filename, 'w') as file:
        file.write(f"Vendor: {vendor_name}\n")
        file.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write("-------------------------------------------------\n")
        file.write(f"{'Product':<20}{'Brand':<15}{'Qty':<5}{'Cost (₹)':<10}\n")
        file.write("-------------------------------------------------\n")
        for item in items:
            file.write(
                f"{item['name']:<20}{item['brand']:<15}"
                f"{item['quantity']:<5}{item['cost_price'] * item['quantity']:<10}\n"
            )
        file.write("-------------------------------------------------\n")
        file.write(f"Total Cost: ₹{total_amount}\n")
    
    print(f"\nRestock invoice generated: {filename}")

def process_sale(products):
    """Handle a sale transaction."""
    customer_name = input("\nEnter customer name: ")
    items = []
    total_amount = 0
    
    while True:
        display_products(products)
        try:
            choice = int(input("\nEnter product number (0 to finish): "))
            if choice == 0:
                break
            product = products[choice - 1]
            quantity = int(input(f"Enter quantity for {product['name']}: "))
            
            if quantity > product['stock']:
                print("Error: Not enough stock!")
                continue
            
            free = quantity // 3  # Buy 3, get 1 free
            total_price = product['selling_price'] * (quantity - free)
            
            items.append({
                'name': product['name'],
                'brand': product['brand'],
                'quantity': quantity,
                'free': free,
                'price': product['selling_price']
            })
            
            total_amount += total_price
            product['stock'] -= (quantity + free)  # Update stock
            
            print(f"Added {quantity} {product['name']} (Free: {free})")
        
        except (ValueError, IndexError):
            print("Invalid input. Try again.")
    
    if items:
        save_products(products)
        generate_sale_invoice(customer_name, items, total_amount)
    else:
        print("No items purchased.")

def process_restock(products):
    """Handle a restock transaction."""
    vendor_name = input("\nEnter vendor name: ")
    items = []
    total_cost = 0
    
    while True:
        display_products(products)
        try:
            choice = int(input("\nEnter product number (0 to finish): "))
            if choice == 0:
                break
            product = products[choice - 1]
            quantity = int(input(f"Enter restock quantity for {product['name']}: "))
            new_cost = int(input(f"Enter new cost price (₹) for {product['name']}: "))
            
            items.append({
                'name': product['name'],
                'brand': product['brand'],
                'quantity': quantity,
                'cost_price': new_cost
            })
            
            total_cost += new_cost * quantity
            product['stock'] += quantity
            product['cost_price'] = new_cost
            product['selling_price'] = new_cost * 2  # Update selling price
            
            print(f"Restocked {quantity} {product['name']}")
        
        except (ValueError, IndexError):
            print("Invalid input. Try again.")
    
    if items:
        save_products(products)
        generate_restock_invoice(vendor_name, items, total_cost)
    else:
        print("No items restocked.")

def main():
    """Main program loop."""
    products = load_products()
    
    while True:
        print("\n===== WeCare Skin Care System =====")
        print("1. Display Products")
        print("2. Process Sale")
        print("3. Restock Products")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ")
        
        if choice == '1':
            display_products(products)
        elif choice == '2':
            process_sale(products)
        elif choice == '3':
            process_restock(products)
        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if _name_ == "_main_":
    main()