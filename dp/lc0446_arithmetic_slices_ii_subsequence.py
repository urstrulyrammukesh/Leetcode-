"""LeetCode 446. Arithmetic Slices II - Subsequence (Hard)
Approach: dp[i][d] = number of sequences (length >= 2) ending at i with difference d; every pair (j, i) extends dp[j][d] into real slices
Time O(n^2), space O(n^2).
"""
from collections import defaultdict


class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        dp = [defaultdict(int) for _ in nums]
        total = 0
        for i in range(len(nums)):
            for j in range(i):
                d = nums[i] - nums[j]
                c = dp[j][d]
                total += c
                dp[i][d] += c + 1
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfArithmeticSlices([2, 4, 6, 8, 10]) == 7
    assert s.numberOfArithmeticSlices([7, 7, 7, 7, 7]) == 16
    assert s.numberOfArithmeticSlices([1]) == 0
    print("lc446 ok")
