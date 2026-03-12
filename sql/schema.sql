CREATE TABLE orders (
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    customer_id VARCHAR(50),
    product_id VARCHAR(50),
    region VARCHAR(50),
    sales FLOAT,
    profit FLOAT,
    quantity INT
);

CREATE TABLE customers (
    customer_id VARCHAR(50),
    segment VARCHAR(50),
    city VARCHAR(100),
    state VARCHAR(100)
);

CREATE TABLE products (
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50)
);