import random
from faker import Faker
import csv
from datetime import datetime, timedelta

fake = Faker()

# --- Config size ---
NUM_USERS = 100_000
NUM_PRODUCTS = 50_000
NUM_ORDERS = 500_000
NUM_ORDER_ITEMS = 2_000_000

# --- Generate Users ---
users = [(i, fake.name(), fake.email()) for i in range(1, NUM_USERS+1)]
with open('users.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['user_id', 'name', 'email'])
    writer.writerows(users)

# --- Generate Products ---
products = [(i, fake.word().capitalize()+" "+str(i), round(random.uniform(10,500),2)) for i in range(1, NUM_PRODUCTS+1)]
with open('products.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['product_id', 'name', 'price'])
    writer.writerows(products)

# --- Generate Orders ---
orders = []
user_order_counts = {i:0 for i in range(1, NUM_USERS+1)}
for i in range(1, NUM_ORDERS+1):
    # mỗi user có 5-20 orders
    user_id = random.randint(1, NUM_USERS)
    while user_order_counts[user_id] >= 20:
        user_id = random.randint(1, NUM_USERS)
    user_order_counts[user_id] += 1
    order_date = fake.date_time_between(start_date='-2y', end_date='now')
    orders.append((i, user_id, order_date.strftime('%Y-%m-%d %H:%M:%S')))

with open('orders.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['order_id', 'user_id', 'order_date'])
    writer.writerows(orders)

# --- Generate OrderItems ---
order_items = []
for i in range(1, NUM_ORDER_ITEMS+1):
    order_id = random.randint(1, NUM_ORDERS)
    product_id = random.randint(1, NUM_PRODUCTS)
    quantity = random.randint(1, 10)
    order_items.append((i, order_id, product_id, quantity))

with open('order_items.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['order_item_id', 'order_id', 'product_id', 'quantity'])
    writer.writerows(order_items)

print("Generate CSV files completed!")