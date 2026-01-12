import csv
import random
import datetime
from datetime import timedelta
import os

# Configuration
NUM_CUSTOMERS = 200
NUM_PRODUCTS = 50
NUM_EMPLOYEES = 20
NUM_ORDERS = 2000  # 2 years of data roughly
START_DATE = datetime.date(2023, 1, 1)
END_DATE = datetime.date(2024, 12, 31)

OUTPUT_DIR = 'data_output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- 1. Regions ---
regions = [
    (1, 'North', 'United States'),
    (2, 'South', 'United States'),
    (3, 'East', 'United States'),
    (4, 'West', 'United States'),
    (5, 'EMEA', 'United Kingdom'),
    (6, 'APAC', 'Australia')
]

with open(f'{OUTPUT_DIR}/regions.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['RegionID', 'RegionName', 'Country'])
    writer.writerows(regions)

print("Regions generated.")

# --- 2. Employees ---
titles = ['Sales Representative', 'Sales Manager', 'Regional Director']
employees = []
for i in range(1, NUM_EMPLOYEES + 1):
    employees.append([
        i,
        f'EmployeeFirst{i}',
        f'EmployeeLast{i}',
        random.choice(titles),
        random.choice(regions)[0],  # Assign random region
        START_DATE - timedelta(days=random.randint(100, 1000)) # Hired before data start
    ])

with open(f'{OUTPUT_DIR}/employees.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['EmployeeID', 'FirstName', 'LastName', 'Title', 'RegionID', 'HireDate'])
    writer.writerows(employees)

print("Employees generated.")

# --- 3. Customers ---
segments = ['Consumer', 'Corporate', 'Home Office']
customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    customers.append([
        i,
        f'CustomerCompany-{i}',
        f'Contact-{i}',
        f'City-{random.randint(1,50)}',
        'United States', # Simplify for now
        random.choice(segments)
    ])

with open(f'{OUTPUT_DIR}/customers.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['CustomerID', 'CompanyName', 'ContactName', 'City', 'Country', 'Segment'])
    writer.writerows(customers)

print("Customers generated.")

# --- 4. Products ---
categories = {
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
    'Office Supplies': ['Binders', 'Art', 'Labels', 'Paper', 'Storage'],
    'Technology': ['Phones', 'Copiers', 'Machines', 'Accessories']
}
products = []
for i in range(1, NUM_PRODUCTS + 1):
    cat = random.choice(list(categories.keys()))
    sub = random.choice(categories[cat])
    cost = round(random.uniform(5, 500), 2)
    margin = random.uniform(0.2, 0.6)
    price = round(cost * (1 + margin), 2)
    
    products.append([
        i,
        f'{sub} Product {i}',
        cat,
        sub,
        cost,
        price,
        1 # IsActive
    ])

with open(f'{OUTPUT_DIR}/products.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['ProductID', 'ProductName', 'Category', 'SubCategory', 'UnitCost', 'UnitPrice', 'IsActive'])
    writer.writerows(products)

print("Products generated.")

# --- 5. Orders & 6. OrderDetails ---
orders = []
order_details = []
order_id_counter = 1
detail_id_counter = 1

current_date = START_DATE
delta = END_DATE - START_DATE

for day in range(delta.days + 1):
    day_date = START_DATE + timedelta(days=day)
    
    # Seasonality: More orders in Q4
    if day_date.month in [10, 11, 12]:
        daily_orders = random.randint(3, 8) 
    else:
        daily_orders = random.randint(1, 4)
        
    for _ in range(daily_orders):
        customer = random.choice(customers)
        employee = random.choice(employees)
        ship_gap = random.randint(1, 7)
        ship_date = day_date + timedelta(days=ship_gap)
        ship_mode = random.choices(['Standard Class', 'Second Class', 'First Class', 'Same Day'], weights=[60, 20, 15, 5])[0]
        
        orders.append([
            order_id_counter,
            day_date,
            customer[0],
            employee[0],
            ship_date,
            ship_mode
        ])
        
        # Order Details (1 to 5 items per order)
        num_items = random.randint(1, 5)
        selected_products = random.sample(products, num_items)
        
        for prod in selected_products:
            qty = random.randint(1, 10)
            discount = 0.0
            if random.random() > 0.7:
                 discount = random.choice([0.05, 0.10, 0.20])
            
            order_details.append([
                detail_id_counter,
                order_id_counter,
                prod[0],
                qty,
                discount
            ])
            detail_id_counter += 1
            
        order_id_counter += 1

with open(f'{OUTPUT_DIR}/orders.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['OrderID', 'OrderDate', 'CustomerID', 'EmployeeID', 'ShipDate', 'ShipMode'])
    writer.writerows(orders)

with open(f'{OUTPUT_DIR}/order_details.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['OrderDetailID', 'OrderID', 'ProductID', 'Quantity', 'Discount'])
    writer.writerows(order_details)

print(f"Orders generated: {len(orders)}")
print(f"Order Lines generated: {len(order_details)}")
print(f"Data generation complete. Check '{OUTPUT_DIR}' folder.")
