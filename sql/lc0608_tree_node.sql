-- LeetCode 608. Tree Node (Medium)
-- Approach: CASE: no parent = Root, is someone's parent = Inner, else Leaf
-- https://leetcode.com/problems/tree-node/

SELECT id,
       CASE
         WHEN p_id IS NULL THEN 'Root'
         WHEN id IN (SELECT p_id FROM Tree WHERE p_id IS NOT NULL) THEN 'Inner'
         ELSE 'Leaf'
       END AS type
FROM Tree;
