# main.py

from sale_invoice import generate_sale_invoice
from restock_invoice import generate_restock_invoice

def main():
    # Define the product file name
    products_file = 'products.txt'
    
    # Example sale
    customer_name = 'Alice'
    purchased_items = [
        {'product_name': 'Vitamin C Serum', 'quantity': 4},
        {'product_name': 'Sunscreen', 'quantity': 3}
    ]
    generate_sale_invoice(products_file, customer_name, purchased_items)
    
    # Example restock
    supplier_name = 'Beauty Supplier Inc.'
    restocked_items = [
        {'product_name': 'Vitamin C Serum', 'quantity': 10, 'cost_price': 100},
        {'product_name': 'Skin Cleanser', 'quantity': 20, 'cost_price': 50}
    ]
    generate_restock_invoice(products_file, supplier_name, restocked_items)

if __name__ == '__main__':
    main()
