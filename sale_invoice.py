# sale_invoice.py

from product_file import read_products, update_products
from datetime import datetime

def generate_sale_invoice(products_file, customer_name, purchased_items):
    """Generates an invoice for a sale and updates the stock in the product file."""
    products = read_products(products_file)
    
    total_amount = 0
    invoice_details = []
    
    for item in purchased_items:
        product = next((p for p in products if p['product_name'] == item['product_name']), None)
        
        if product and product['quantity'] >= item['quantity']:
            selling_price = product['cost_price'] * 2  # Assuming 200% markup
            free_items = item['quantity'] // 3  # Buy 3 get 1 free
            paid_quantity = item['quantity'] - free_items
            amount = paid_quantity * selling_price
            
            # Update product stock
            product['quantity'] -= item['quantity']
            
            invoice_details.append({
                'product_name': item['product_name'],
                'brand_name': product['brand_name'],
                'quantity_sold': item['quantity'],
                'free_items': free_items,
                'paid_quantity': paid_quantity,
                'amount': amount
            })
            
            total_amount += amount
    
    # Update product file after sale
    update_products(products_file, products)
    
    # Generate invoice text
    invoice_file = f"invoice_{customer_name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
    with open(invoice_file, 'w') as file:
        file.write(f"Sale Invoice - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Customer: {customer_name}\n\n")
        for detail in invoice_details:
            file.write(f"Product: {detail['product_name']}\n")
            file.write(f"Brand: {detail['brand_name']}\n")
            file.write(f"Quantity Sold: {detail['quantity_sold']}\n")
            file.write(f"Free Items: {detail['free_items']}\n")
            file.write(f"Paid Quantity: {detail['paid_quantity']}\n")
            file.write(f"Amount: ₹{detail['amount']}\n\n")
        file.write(f"Total Amount: ₹{total_amount}\n")

    print(f"Invoice generated: {invoice_file}")
