-- LeetCode 175. Combine Two Tables (Easy)
-- Approach: LEFT JOIN keeps every person even without an address
-- https://leetcode.com/problems/combine-two-tables/

SELECT p.firstName, p.lastName, a.city, a.state
FROM Person p
LEFT JOIN Address a ON p.personId = a.personId;
