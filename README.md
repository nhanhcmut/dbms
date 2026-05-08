# Database Query Processing Comparison

## PostgreSQL vs Cassandra

## 1. Introduction

This project compares query processing performance between two popular Database Management Systems:

- PostgreSQL (Relational Database)
- Cassandra (NoSQL Distributed Database)

The experiment uses a simulated e-commerce dataset containing:

- Users
- Products
- Orders
- Order Items

The goal is to evaluate how each DBMS handles:

- Primary key lookup
- Range queries
- Join operations
- Large-scale data import
- Query execution performance

---

# 2. Project Structure

```text
dbcompare/
│
├── dbms.py
├── docker-compose.yml
├── users.csv
├── products.csv
├── orders.csv
├── order_items.csv
│
├── postgres_data/
├── cassandra_data/
└── cassandra_logs/
```

---

# 3. Requirements

Install the following software:

- Docker Desktop
- Python 3
- pip

---

# 4. Install Python Dependency

```bash
pip install faker
```

---

# 5. Generate Dataset

Run the Python script:

```bash
python dbms.py
```

Generated files:

```text
users.csv
products.csv
orders.csv
order_items.csv
```

Dataset size:

| Table       | Records   |
| ----------- | --------- |
| Users       | 100,000   |
| Products    | 50,000    |
| Orders      | 500,000   |
| Order Items | 2,000,000 |

---

# 6. Docker Compose Configuration

Create `docker-compose.yml`

```yaml
version: "3.8"

services:
  cassandra:
    image: cassandra:4.0
    container_name: cassandra_db
    ports:
      - "9042:9042"
    environment:
      - CASSANDRA_CLUSTER_NAME=cloudinfra
      - MAX_HEAP_SIZE=512M
      - HEAP_NEWSIZE=100M
    volumes:
      - ./cassandra_data:/var/lib/cassandra
      - ./cassandra_logs:/var/log/cassandra
      - ./:/csv
    restart: always

  postgres:
    image: postgres:15
    container_name: postgres-db
    ports:
      - "5432:5432"
    environment:
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=123456
      - POSTGRES_DB=postgres
    volumes:
      - ./postgres_data:/var/lib/postgresql/data
      - ./:/csv
    restart: always
```

---

# 7. Start Containers

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

---

# 8. PostgreSQL Setup

## Enter PostgreSQL

```bash
docker exec -it postgres-db psql -U postgres
```

---

## Create Tables

```sql
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name TEXT,
    email TEXT
);

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name TEXT,
    price NUMERIC(10,2)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    user_id INT,
    order_date TIMESTAMP
);

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT
);
```

---

## Create Indexes

```sql
CREATE INDEX idx_orders_user_id
ON orders(user_id);

CREATE INDEX idx_order_items_order_id
ON order_items(order_id);

CREATE INDEX idx_order_items_product_id
ON order_items(product_id);
```

---

## Import CSV Files

```sql
\copy users FROM '/csv/users.csv' DELIMITER ',' CSV HEADER;

\copy products FROM '/csv/products.csv' DELIMITER ',' CSV HEADER;

\copy orders FROM '/csv/orders.csv' DELIMITER ',' CSV HEADER;

\copy order_items FROM '/csv/order_items.csv' DELIMITER ',' CSV HEADER;
```

---

## Verify Data

```sql
SELECT COUNT(*) FROM users;

SELECT COUNT(*) FROM products;

SELECT COUNT(*) FROM orders;

SELECT COUNT(*) FROM order_items;
```

---

# 9. Cassandra Setup

## Enter Cassandra

```bash
docker exec -it cassandra_db cqlsh
```

---

## Create Keyspace

```sql
CREATE KEYSPACE ecommerce
WITH replication = {
    'class': 'SimpleStrategy',
    'replication_factor': 1
};
```

Use keyspace:

```sql
USE ecommerce;
```

---

## Create Tables

```sql
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    name TEXT,
    email TEXT
);

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name TEXT,
    price DECIMAL
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    user_id INT,
    order_date TIMESTAMP
);

CREATE TABLE order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT
);
```

---

# 10. Import CSV into Cassandra

## Users

```sql
COPY users (user_id, name, email)
FROM '/csv/users.csv'
WITH HEADER = TRUE;
```

---

## Products

```sql
COPY products (product_id, name, price)
FROM '/csv/products.csv'
WITH HEADER = TRUE;
```

---

## Orders

```sql
COPY orders (order_id, user_id, order_date)
FROM '/csv/orders.csv'
WITH HEADER = TRUE;
```

---

## Order Items

```sql
COPY order_items (order_item_id, order_id, product_id, quantity)
FROM '/csv/order_items.csv'
WITH HEADER = TRUE;
```

---

# 11. Verify Cassandra Data

```sql
SELECT COUNT(*) FROM users;

SELECT COUNT(*) FROM products;

SELECT COUNT(*) FROM orders;

SELECT COUNT(*) FROM order_items;
```

---

# 12. Example Queries

## PostgreSQL

### Primary Key Lookup

```sql
SELECT * FROM users
WHERE user_id = 500;
```

---

### Range Query

```sql
SELECT * FROM orders
WHERE order_date BETWEEN '2025-01-01' AND '2025-03-01';
```

---

### Join Query

```sql
SELECT u.name, o.order_id
FROM users u
JOIN orders o
ON u.user_id = o.user_id
LIMIT 10;
```

---

# Cassandra

### Primary Key Lookup

```sql
SELECT * FROM users
WHERE user_id = 500;
```

---

### Invalid Range Query

```sql
SELECT * FROM orders
WHERE order_date > '2025-01-01';
```

Cassandra rejects this query because `order_date` is not part of the primary key.

---

# 13. Common Issues

## PostgreSQL Cannot Find CSV

Wrong:

```sql
\copy users FROM 'D:/mmt/dbcompare/users.csv'
```

Correct:

```sql
\copy users FROM '/csv/users.csv'
```

Reason:

```yaml
- ./:/csv
```

The project folder is mounted into Docker container as `/csv`.

---

## Cassandra Connection Refused

Restart container:

```bash
docker restart cassandra_db
```

Wait around 30–60 seconds before reconnecting.

Check logs:

```bash
docker logs -f cassandra_db
```

Wait until:

```text
Startup complete
```

---

# 14. Stop Containers

```bash
docker compose down
```

---

# 15. Remove All Data

```bash
docker compose down -v
```

Delete folders:

```text
postgres_data/
cassandra_data/
cassandra_logs/
```

---


Project Topic:

**Query Processing Comparison Between PostgreSQL and Cassandra**
