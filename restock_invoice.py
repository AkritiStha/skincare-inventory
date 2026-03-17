# restock_invoice.py

from product_file import read_products, update_products
from datetime import datetime

def generate_restock_invoice(products_file, supplier_name, restocked_items):
    """Generates an invoice for restocking and updates the product details file."""
    products = read_products(products_file)
    
    total_cost = 0
    invoice_details = []
    
    for item in restocked_items:
        product = next((p for p in products if p['product_name'] == item['product_name']), None)
        
        if product:
            product['quantity'] += item['quantity']
            cost_price = item['cost_price']
            total_cost_for_product = item['quantity'] * cost_price
            total_cost += total_cost_for_product
            
            invoice_details.append({
                'product_name': item['product_name'],
                'brand_name': product['brand_name'],
                'quantity_bought': item['quantity'],
                'cost_price': cost_price,
                'total_cost': total_cost_for_product
            })
    
    # Update product file after restock
    update_products(products_file, products)
    
    # Generate invoice text
    invoice_file = f"restock_invoice_{supplier_name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
    with open(invoice_file, 'w') as file:
        file.write(f"Restock Invoice - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Supplier: {supplier_name}\n\n")
        for detail in invoice_details:
            file.write(f"Product: {detail['product_name']}\n")
            file.write(f"Brand: {detail['brand_name']}\n")
            file.write(f"Quantity Bought: {detail['quantity_bought']}\n")
            file.write(f"Cost Price: ₹{detail['cost_price']}\n")
            file.write(f"Total Cost: ₹{detail['total_cost']}\n\n")
        file.write(f"Total Cost: ₹{total_cost}\n")
    
    print(f"Restock invoice generated: {invoice_file}")
