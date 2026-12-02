-- LeetCode 1193. Monthly Transactions I (Medium)
-- Approach: DATE_FORMAT to month; conditional sums with SUM(condition) and SUM(IF(...))
-- https://leetcode.com/problems/monthly-transactions-i/

SELECT DATE_FORMAT(trans_date, '%Y-%m') AS month,
       country,
       COUNT(*) AS trans_count,
       SUM(state = 'approved') AS approved_count,
       SUM(amount) AS trans_total_amount,
       SUM(IF(state = 'approved', amount, 0)) AS approved_total_amount
FROM Transactions
GROUP BY month, country;
