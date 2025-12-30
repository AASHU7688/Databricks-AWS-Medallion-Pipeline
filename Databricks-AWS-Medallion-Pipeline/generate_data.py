import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_ecommerce_data(num_records=10000):
    """
    Generates a synthetic e-commerce dataset.
    """
    print(f"Generating {num_records} records...")
    
    # Seed for reproducibility
    np.random.seed(42)
    random.seed(42)

    # 1. Customers
    customer_ids = [f"CUST-{i:05d}" for i in range(1, 1001)]
    countries = ['USA', 'UK', 'Canada', 'Germany', 'France', 'India', 'Australia']
    
    # 2. Products
    products = {
        'PROD-001': {'name': 'Wireless Headphones', 'category': 'Electronics', 'price': 150.00},
        'PROD-002': {'name': 'Smart Watch', 'category': 'Electronics', 'price': 250.00},
        'PROD-003': {'name': 'Running Shoes', 'category': 'Apparel', 'price': 85.00},
        'PROD-004': {'name': 'Yoga Mat', 'category': 'Fitness', 'price': 25.00},
        'PROD-005': {'name': 'Coffee Maker', 'category': 'Home', 'price': 45.00},
        'PROD-006': {'name': 'Gaming Laptop', 'category': 'Electronics', 'price': 1200.00},
        'PROD-007': {'name': 'Office Chair', 'category': 'Furniture', 'price': 150.00},
        'PROD-008': {'name': 'Bluetooth Speaker', 'category': 'Electronics', 'price': 60.00},
        'PROD-009': {'name': 'Denim Jeans', 'category': 'Apparel', 'price': 55.00},
        'PROD-010': {'name': 'Blender', 'category': 'Home', 'price': 35.00}
    }
    product_ids = list(products.keys())

    # 3. Generate Transactions
    data = []
    
    start_date = datetime(2023, 1, 1)
    
    for i in range(num_records):
        order_id = f"ORD-{i:06d}"
        customer_id = random.choice(customer_ids)
        product_id = random.choice(product_ids)
        product_info = products[product_id]
        
        # Random date within last year
        days_offset = random.randint(0, 365)
        order_date = start_date + timedelta(days=days_offset)
        
        quantity = random.randint(1, 5)
        # Introduce some noise/outliers (e.g., negative quantity for returns, though we'll keep it simple for now or handle in Silver)
        
        # 5% chance of missing customer_id (dirty data)
        if random.random() < 0.05:
            customer_id = None
            
        # 2% chance of duplicate records (we will simulate by appending same row later if needed, 
        # but here we'll just let random chance handle logic or keep unique IDs)
        
        record = {
            'order_id': order_id,
            'customer_id': customer_id,
            'customer_country': random.choice(countries),
            'product_id': product_id,
            'product_name': product_info['name'],
            'product_category': product_info['category'],
            'quantity': quantity,
            'price_per_unit': product_info['price'],
            'total_amount': quantity * product_info['price'],
            'order_date': order_date.strftime('%Y-%m-%d %H:%M:%S'),
            'payment_method': random.choice(['Credit Card', 'PayPal', 'Debit Card', 'Apple Pay']),
            'transaction_status': random.choice(['Completed', 'Completed', 'Completed', 'Pending', 'Failed']) # Weighted towards Completed
        }
        data.append(record)

    df = pd.DataFrame(data)
    
    # Introduce Duplicates (approx 1% of data)
    duplicates = df.sample(frac=0.01)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    output_path = r"d:\Data Bricks\Databricks-AWS-Medallion-Pipeline\data\sample_dataset.csv"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df = generate_ecommerce_data(20000) # 20k records
    df.to_csv(output_path, index=False)
    print(f"Dataset generated at: {output_path}")
    print(f"Total Records: {len(df)}")
