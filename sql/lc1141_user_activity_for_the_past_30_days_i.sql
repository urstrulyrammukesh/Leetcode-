-- LeetCode 1141. User Activity for the Past 30 Days I (Easy)
-- Approach: Date range filter, then COUNT(DISTINCT user_id) per day
-- https://leetcode.com/problems/user-activity-for-the-past-30-days-i/

SELECT activity_date AS day, COUNT(DISTINCT user_id) AS active_users
FROM Activity
WHERE activity_date BETWEEN '2019-06-28' AND '2019-07-27'
GROUP BY activity_date;
