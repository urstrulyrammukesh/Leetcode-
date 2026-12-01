"""LeetCode 1979. Find Greatest Common Divisor of Array (Easy)
Approach: gcd of the smallest and the largest value
Time O(n), space O(1).
"""
from math import gcd


class Solution:
    def findGCD(self, nums: list[int]) -> int:
        return gcd(min(nums), max(nums))


if __name__ == "__main__":
    s = Solution()
    assert s.findGCD([2, 5, 6, 9, 10]) == 2
    assert s.findGCD([7, 5, 6, 8, 3]) == 1
    assert s.findGCD([3, 3]) == 3
    print("lc1979 ok")
