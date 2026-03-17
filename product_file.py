# product_file.py

import os
from datetime import datetime

def read_products(file_name):
    """Reads product details from the file and returns a list of products."""
    products = []
    try:
        with open(file_name, 'r') as file:
            lines = file.readlines()
            for line in lines:
                parts = line.strip().split(', ')
                if len(parts) == 5:
                    products.append({
                        'product_name': parts[0],
                        'brand_name': parts[1],
                        'quantity': int(parts[2]),
                        'cost_price': float(parts[3]),
                        'country_of_origin': parts[4]
                    })
    except FileNotFoundError:
        print(f"Error: {file_name} not found.")
    return products

def update_products(file_name, products):
    """Updates the product details file after a transaction or restock."""
    try:
        with open(file_name, 'w') as file:
            for product in products:
                line = f"{product['product_name']}, {product['brand_name']}, {product['quantity']}, {product['cost_price']}, {product['country_of_origin']}\n"
                file.write(line)
    except Exception as e:
        print(f"Error: {e}")
