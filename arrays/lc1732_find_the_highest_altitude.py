"""LeetCode 1732. Find the Highest Altitude (Easy)
Approach: Running prefix sum of the gains; track the maximum (starting at 0)
Time O(n), space O(1).
"""


class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        best = cur = 0
        for g in gain:
            cur += g
            best = max(best, cur)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.largestAltitude([-5, 1, 5, 0, -7]) == 1
    assert s.largestAltitude([-4, -3, -2, -1, 4, 3, 2]) == 0
    print("lc1732 ok")
