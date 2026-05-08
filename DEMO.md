# Query Processing Test Script (PostgreSQL vs Cassandra)
Trường Đại Học Bách Khoa TP.HCM  
Khoa Khoa Học & Kỹ Thuật Máy Tính  

---

# =========================
# SCENARIO 1: PK LOOKUP
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_id = 10001;

---

## Cassandra
SELECT *
FROM orders_by_user
WHERE user_id = 1111
AND order_id = 10001;

---

# =========================
# SCENARIO 2: RANGE QUERY
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE user_id = 1111
AND order_date > '2024-01-05';

---

## Cassandra
TRACING ON;

SELECT *
FROM orders_by_user
WHERE user_id = 1111
AND order_date > '2024-01-05';

TRACING OFF;

---

# =========================
# SCENARIO 3: RANGE QUERY (KEY FIELD ANALYSIS)
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM Orders
WHERE user_id = 1111
AND order_date > '2024-01-05';

---

## Cassandra
TRACING ON;

SELECT *
FROM orders_by_user
WHERE user_id = 1111
AND order_date > '2024-01-05';

TRACING OFF;

---

# =========================
# SCENARIO 4: JOIN QUERY
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT o.order_id, p.name, oi.quantity
FROM Orders o
JOIN OrderItems oi ON o.order_id = oi.order_id
JOIN Products p ON oi.product_id = p.product_id;

---

## Cassandra (Expected Failure)
SELECT o.order_id, p.name, oi.quantity
FROM Orders o
JOIN OrderItems oi ON o.order_id = oi.order_id
JOIN Products p ON oi.product_id = p.product_id;

---

# =========================
# SCENARIO 5: AGGREGATION QUERY
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT order_id,
SUM(quantity) AS total_quantity
FROM OrderItems
GROUP BY order_id;

---

## Cassandra
SELECT order_id,
SUM(quantity)
FROM order_items_by_order
GROUP BY order_id;

---

# =========================
# SCENARIO 6: FULL TABLE SCAN
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM orders;

---

## Cassandra
SELECT *
FROM orders_by_user;

---

# =========================
# SCENARIO 7: HIGH SELECTIVITY FILTER
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE user_id = 1;

---

## Cassandra
SELECT *
FROM orders_by_user
WHERE user_id = 1;

---

# =========================
# SCENARIO 8: COMBINED FILTER
# =========================

## PostgreSQL
EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE user_id = 1111
AND order_date > '2024-01-01'
AND order_id < 500000;

---

## Cassandra
SELECT *
FROM orders_by_user
WHERE user_id = 1111
AND order_date > '2024-01-01';

---

# =========================
# NOTES FOR VIDEO DEMO
# =========================

PostgreSQL:
- Always use EXPLAIN ANALYZE
- Observe: Seq Scan / Parallel Seq Scan / Hash Join / HashAggregate
- Focus on execution time + rows removed

Cassandra:
- Always enable TRACING ON
- Observe:
  - single-partition query
  - SSTable + memtable merge
  - rejected queries (JOIN / aggregation)
  - predictable access pattern

Key comparison points:
- Query flexibility (PostgreSQL)
- Schema dependency (Cassandra)
- Runtime optimization vs design-time optimization
- Distributed execution constraints