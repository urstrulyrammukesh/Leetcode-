-- LeetCode 620. Not Boring Movies (Easy)
-- Approach: Filter odd ids and non-boring descriptions, sort by rating
-- https://leetcode.com/problems/not-boring-movies/

SELECT *
FROM Cinema
WHERE id % 2 = 1 AND description <> 'boring'
ORDER BY rating DESC;
