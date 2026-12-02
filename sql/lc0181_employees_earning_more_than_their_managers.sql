-- LeetCode 181. Employees Earning More Than Their Managers (Easy)
-- Approach: Self-join the table: each employee row next to its manager row
-- https://leetcode.com/problems/employees-earning-more-than-their-managers/

SELECT e.name AS Employee
FROM Employee e
JOIN Employee m ON e.managerId = m.id
WHERE e.salary > m.salary;
