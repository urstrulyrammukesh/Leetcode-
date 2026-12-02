-- LeetCode 601. Human Traffic of Stadium (Hard)
-- Approach: Gaps-and-islands: id - ROW_NUMBER() is constant across a run of consecutive ids; keep runs of length >= 3
-- https://leetcode.com/problems/human-traffic-of-stadium/

WITH t AS (
  SELECT *, id - ROW_NUMBER() OVER (ORDER BY id) AS grp
  FROM Stadium
  WHERE people >= 100
)
SELECT id, visit_date, people
FROM t
WHERE grp IN (SELECT grp FROM t GROUP BY grp HAVING COUNT(*) >= 3)
ORDER BY visit_date;
