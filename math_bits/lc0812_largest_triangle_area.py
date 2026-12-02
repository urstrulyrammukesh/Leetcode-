"""LeetCode 812. Largest Triangle Area (Easy)
Approach: Try every triple of points and use the shoelace formula for the area
Time O(n^3), space O(1).
"""
from itertools import combinations


class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        best = 0.0
        for (x1, y1), (x2, y2), (x3, y3) in combinations(points, 3):
            best = max(best, abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.largestTriangleArea([[0, 0], [0, 1], [1, 0], [0, 2], [2, 0]]) == 2.0
    assert s.largestTriangleArea([[1, 0], [0, 0], [0, 1]]) == 0.5
    print("lc812 ok")
