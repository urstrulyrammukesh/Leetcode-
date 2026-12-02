-- LeetCode 584. Find Customer Referee (Easy)
-- Approach: NULL is not <> 2, so check IS NULL separately
-- https://leetcode.com/problems/find-customer-referee/

SELECT name
FROM Customer
WHERE referee_id IS NULL OR referee_id <> 2;
