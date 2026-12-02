-- LeetCode 1070. Product Sales Analysis III (Medium)
-- Approach: Tuple IN against (product, first year) keeps every sale in that year
-- https://leetcode.com/problems/product-sales-analysis-iii/

SELECT product_id, year AS first_year, quantity, price
FROM Sales
WHERE (product_id, year) IN (
  SELECT product_id, MIN(year) FROM Sales GROUP BY product_id
);
