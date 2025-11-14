# generate_data.py
import csv, random
from faker import Faker
from datetime import datetime
fake = Faker()
Faker.seed(42)
random.seed(42)

N_CUSTOMERS = 300
N_PRODUCTS = 150
N_ORDERS = 800
MAX_ITEMS_PER_ORDER = 5

# Products
categories = ["Electronics","Home","Clothing","Books","Sporting","Beauty","Toys"]
products = []
for i in range(1, N_PRODUCTS+1):
    price = round(random.uniform(5, 500), 2)
    cost = round(price * random.uniform(0.4, 0.85), 2)
    products.append({
        "product_id": i,
        "sku": f"SKU-{1000+i}",
        "name": fake.word().title() + " " + fake.word().title(),
        "category": random.choice(categories),
        "price": price,
        "cost": cost,
        "active": random.choice([True, True, True, False])
    })

# Customers
customers = []
for i in range(1, N_CUSTOMERS+1):
    customers.append({
        "customer_id": i,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "signup_date": fake.date_between(start_date='-3y', end_date='today').isoformat(),
        "country": fake.country(),
        "city": fake.city(),
        "phone": fake.phone_number()
    })

# Orders and order_items
orders = []
order_items = []
order_id = 1
order_item_id = 1
for _ in range(N_ORDERS):
    cid = random.randint(1, N_CUSTOMERS)
    order_date = fake.date_between(start_date='-2y', end_date='today')
    status = random.choices(["placed","shipped","delivered","returned","canceled"], weights=[30,30,30,5,5])[0]
    items_count = random.randint(1, MAX_ITEMS_PER_ORDER)
    total = 0.0
    shipping = round(random.uniform(0, 25), 2)
    orders.append({
        "order_id": order_id,
        "customer_id": cid,
        "order_date": order_date.isoformat(),
        "status": status,
        "total_amount": 0.0,
        "shipping_cost": shipping
    })
    for _i in range(items_count):
        p = random.choice(products)
        qty = random.randint(1, 3)
        discount = round(random.choice([0.0, 0.05, 0.10, 0.15]), 2)
        unit_price = p["price"]
        line_total = round((unit_price * qty) * (1 - discount), 2)
        total += line_total
        order_items.append({
            "order_item_id": order_item_id,
            "order_id": order_id,
            "product_id": p["product_id"],
            "quantity": qty,
            "unit_price": unit_price,
            "discount": discount
        })
        order_item_id += 1
    total += shipping
    orders[-1]["total_amount"] = round(total, 2)
    order_id += 1

# Inventory
warehouses = [1,2,3]
inventory = []
for p in products:
    inventory.append({
        "product_id": p["product_id"],
        "warehouse_id": random.choice(warehouses),
        "stock": random.randint(0, 500),
        "restock_date": (fake.date_between(start_date='-30d', end_date='+90d').isoformat()
                         if random.random() < 0.3 else "")
    })

# Write CSV helper
def write_csv(filename, rows, fieldnames):
    import csv
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {filename} [{len(rows)} rows]")

write_csv("products.csv", products, ["product_id","sku","name","category","price","cost","active"])
write_csv("customers.csv", customers, ["customer_id","first_name","last_name","email","signup_date","country","city","phone"])
write_csv("orders.csv", orders, ["order_id","customer_id","order_date","status","total_amount","shipping_cost"])
write_csv("order_items.csv", order_items, ["order_item_id","order_id","product_id","quantity","unit_price","discount"])
write_csv("inventory.csv", inventory, ["product_id","warehouse_id","stock","restock_date"])
