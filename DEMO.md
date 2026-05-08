-- =====================================================
-- SCENARIO 1: PRIMARY KEY LOOKUP
-- =====================================================

-- PostgreSQL
EXPLAIN ANALYZE
SELECT \*
FROM users
WHERE user_id = 1234;

-- Cassandra
TRACING ON;

SELECT \*
FROM users
WHERE user_id = 1234;

TRACING OFF;

-- =====================================================
-- SCENARIO 2: RANGE QUERY (INVALID IN CASSANDRA)
-- =====================================================

-- PostgreSQL
EXPLAIN ANALYZE
SELECT \*
FROM orders
WHERE user_id = 1
AND order_date > '2024-01-01';

-- Cassandra
SELECT \*
FROM orders
WHERE user_id = 1
AND order_date > '2024-01-01';

-- =====================================================
-- SCENARIO 3: VALID RANGE QUERY ON CLUSTERING KEY
-- =====================================================

-- Cassandra table
CREATE TABLE orders_by_user (
user_id INT,
order_date TIMESTAMP,
order_id INT,
PRIMARY KEY (user_id, order_date)
) WITH CLUSTERING ORDER BY (order_date DESC);

-- PostgreSQL
EXPLAIN ANALYZE
SELECT \*
FROM orders
WHERE user_id = 1
AND order_date > '2024-01-01';

-- Cassandra
TRACING ON;

SELECT \*
FROM orders_by_user
WHERE user_id = 1
AND order_date > '2024-01-01';

TRACING OFF;

-- =====================================================
-- SCENARIO 4: JOIN QUERY
-- =====================================================

-- PostgreSQL
EXPLAIN ANALYZE
SELECT o.order_id, p.name, oi.quantity
FROM orders o
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id;

-- Cassandra (unsupported)
SELECT o.order_id, p.name, oi.quantity
FROM orders o
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id;

-- =====================================================
-- SCENARIO 5: AGGREGATION QUERY
-- =====================================================

-- PostgreSQL
EXPLAIN ANALYZE
SELECT order_id,
SUM(quantity) AS total_quantity
FROM order_items
GROUP BY order_id;

-- Cassandra
SELECT order_id,
SUM(quantity)
FROM order_items_by_order
GROUP BY order_id;
