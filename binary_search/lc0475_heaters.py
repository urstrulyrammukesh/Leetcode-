"""LeetCode 475. Heaters (Medium)
Approach: Sort heaters; for each house binary search the nearest heater on each side; the radius is the worst house
Time O((n + m) log m), space O(m).
"""
import bisect


class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
        heaters = sorted(heaters)
        best = 0
        for h in houses:
            i = bisect.bisect_left(heaters, h)
            left = h - heaters[i - 1] if i else float("inf")
            right = heaters[i] - h if i < len(heaters) else float("inf")
            best = max(best, min(left, right))
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findRadius([1, 2, 3], [2]) == 1
    assert s.findRadius([1, 2, 3, 4], [1, 4]) == 1
    assert s.findRadius([1, 5], [2]) == 3
    print("lc475 ok")
