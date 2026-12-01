"""LeetCode 447. Number of Boomerangs (Medium)
Approach: For each middle point count points by squared distance; c points at the same distance give c*(c-1) ordered pairs
Time O(n^2), space O(n).
"""
from collections import Counter


class Solution:
    def numberOfBoomerangs(self, points: list[list[int]]) -> int:
        total = 0
        for x1, y1 in points:
            dist = Counter((x1 - x2) ** 2 + (y1 - y2) ** 2 for x2, y2 in points)
            total += sum(c * (c - 1) for c in dist.values())
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfBoomerangs([[0, 0], [1, 0], [2, 0]]) == 2
    assert s.numberOfBoomerangs([[1, 1], [2, 2], [3, 3]]) == 2
    assert s.numberOfBoomerangs([[1, 1]]) == 0
    print("lc447 ok")
