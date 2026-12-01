"""LeetCode 452. Minimum Number of Arrows to Burst Balloons (Medium)
Approach: Sort balloons by end. Shoot at the end of the first balloon; it bursts every balloon
that starts at or before that point. The next balloon starting after it needs a new arrow.
Time O(n log n), space O(1) besides sorting.
"""


class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        arrows, shot = 0, float("-inf")
        for start, end in sorted(points, key=lambda p: p[1]):
            if start > shot:
                arrows += 1
                shot = end
        return arrows


if __name__ == "__main__":
    s = Solution()
    assert s.findMinArrowShots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert s.findMinArrowShots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert s.findMinArrowShots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert s.findMinArrowShots([[-2147483648, 2147483647]]) == 1
    print("lc452 ok")
