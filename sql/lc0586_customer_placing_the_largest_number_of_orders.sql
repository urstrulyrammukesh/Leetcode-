-- LeetCode 586. Customer Placing the Largest Number of Orders (Easy)
-- Approach: GROUP BY customer, ORDER BY COUNT(*) DESC, LIMIT 1
-- https://leetcode.com/problems/customer-placing-the-largest-number-of-orders/

SELECT customer_number
FROM Orders
GROUP BY customer_number
ORDER BY COUNT(*) DESC
LIMIT 1;
