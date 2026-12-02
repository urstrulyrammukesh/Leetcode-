-- LeetCode 1045. Customers Who Bought All Products (Medium)
-- Approach: Distinct products per customer must equal the total number of products
-- https://leetcode.com/problems/customers-who-bought-all-products/

SELECT customer_id
FROM Customer
GROUP BY customer_id
HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM Product);
