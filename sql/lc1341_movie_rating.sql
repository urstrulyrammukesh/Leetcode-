-- LeetCode 1341. Movie Rating (Medium)
-- Approach: Two top-1 queries (most ratings, best February average) joined with UNION ALL
-- https://leetcode.com/problems/movie-rating/

(SELECT u.name AS results
 FROM MovieRating r JOIN Users u USING (user_id)
 GROUP BY u.user_id, u.name
 ORDER BY COUNT(*) DESC, u.name
 LIMIT 1)
UNION ALL
(SELECT m.title
 FROM MovieRating r JOIN Movies m USING (movie_id)
 WHERE r.created_at BETWEEN '2020-02-01' AND '2020-02-29'
 GROUP BY m.movie_id, m.title
 ORDER BY AVG(r.rating) DESC, m.title
 LIMIT 1);
