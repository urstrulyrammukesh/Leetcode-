-- LeetCode 178. Rank Scores (Medium)
-- Approach: DENSE_RANK() window function: ties share a rank, no gaps
-- https://leetcode.com/problems/rank-scores/

SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) AS `rank`
FROM Scores
ORDER BY score DESC;
