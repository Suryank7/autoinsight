import pandas as pd
import os

# Paths
INPUT_DIR = 'data_output'
OUTPUT_FILE = 'etl/processed_fact_sales.csv'

def run_etl():
    print("Starting Python ETL Process...")

    # 1. Load Data
    orders = pd.read_csv(f'{INPUT_DIR}/orders.csv', parse_dates=['OrderDate', 'ShipDate'])
    details = pd.read_csv(f'{INPUT_DIR}/order_details.csv')
    products = pd.read_csv(f'{INPUT_DIR}/products.csv')

    # 2. Merge Data (Fact Engineering)
    # Join Details -> Orders
    fact = pd.merge(details, orders, on='OrderID', how='left')

    # Join Fact -> Products (to get Cost/Price for calculations)
    fact = pd.merge(fact, products[['ProductID', 'UnitPrice', 'UnitCost']], on='ProductID', how='left')

    # 3. Calculations
    # Revenue = Price * Qty * (1 - Discount)
    fact['Revenue'] = fact['Quantity'] * fact['UnitPrice'] * (1 - fact['Discount'])
    
    # Cost = Cost * Qty
    fact['TotalCost'] = fact['Quantity'] * fact['UnitCost']
    
    # Profit
    fact['Profit'] = fact['Revenue'] - fact['TotalCost']

    # 4. Data Quality Check
    print(f"Total Revenue: ${fact['Revenue'].sum():,.2f}")
    print(f"Total Profit: ${fact['Profit'].sum():,.2f}")
    
    missing_dates = fact['OrderDate'].isnull().sum()
    if missing_dates > 0:
        print(f"WARNING: {missing_dates} records missing OrderDate!")

    # 5. Export for Power BI
    fact.to_csv(OUTPUT_FILE, index=False)
    print(f"ETL Complete. Processed data saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    run_etl()
