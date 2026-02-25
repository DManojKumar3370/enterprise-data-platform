CREATE TABLE products (
  product_id INT PRIMARY KEY,
  name VARCHAR(255),
  category VARCHAR(100),
  price DECIMAL(10,2)
);

CREATE TABLE sales (
  sale_id INT PRIMARY KEY,
  product_id INT REFERENCES products(product_id),
  sale_date TIMESTAMP,
  quantity INT,
  total_amount DECIMAL(10,2)
);

INSERT INTO products (product_id, name, category, price) VALUES
(1, 'Product A', 'Category 1', 10.00),
(2, 'Product B', 'Category 1', 15.00),
(3, 'Product C', 'Category 2', 20.00),
(4, 'Product D', 'Category 2', 25.00),
(5, 'Product E', 'Category 3', 30.00);

INSERT INTO sales (sale_id, product_id, sale_date, quantity, total_amount) VALUES
(1, 1, NOW() - INTERVAL '10 days', 2, 20.00),
(2, 2, NOW() - INTERVAL '9 days', 1, 15.00),
(3, 3, NOW() - INTERVAL '8 days', 3, 60.00),
(4, 4, NOW() - INTERVAL '7 days', 1, 25.00),
(5, 5, NOW() - INTERVAL '6 days', 4, 120.00),
(6, 1, NOW() - INTERVAL '5 days', 1, 10.00),
(7, 2, NOW() - INTERVAL '4 days', 2, 30.00),
(8, 3, NOW() - INTERVAL '3 days', 1, 20.00),
(9, 4, NOW() - INTERVAL '2 days', 3, 75.00),
(10, 5, NOW() - INTERVAL '1 days', 2, 60.00);
