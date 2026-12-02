-- LeetCode 184. Department Highest Salary (Medium)
-- Approach: Tuple IN against (department, max salary) keeps ties
-- https://leetcode.com/problems/department-highest-salary/

SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee e
JOIN Department d ON e.departmentId = d.id
WHERE (e.departmentId, e.salary) IN (
  SELECT departmentId, MAX(salary) FROM Employee GROUP BY departmentId
);
