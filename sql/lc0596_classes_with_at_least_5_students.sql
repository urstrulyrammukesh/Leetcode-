-- LeetCode 596. Classes With at Least 5 Students (Easy)
-- Approach: HAVING filters groups after GROUP BY
-- https://leetcode.com/problems/classes-with-at-least-5-students/

SELECT class
FROM Courses
GROUP BY class
HAVING COUNT(student) >= 5;
