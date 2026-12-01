"""LeetCode 539. Minimum Time Difference (Medium)
Approach: Convert to minutes and sort; check neighbours and the wrap-around gap from the last time to the first
Time O(n log n), space O(n).
"""


class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        mins = sorted(int(t[:2]) * 60 + int(t[3:]) for t in timePoints)
        best = 1440 - mins[-1] + mins[0]
        for a, b in zip(mins, mins[1:]):
            best = min(best, b - a)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findMinDifference(["23:59", "00:00"]) == 1
    assert s.findMinDifference(["00:00", "23:59", "00:00"]) == 0
    print("lc539 ok")
