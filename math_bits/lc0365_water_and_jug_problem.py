"""LeetCode 365. Water and Jug Problem (Medium)
Approach: Bezout's identity: reachable amounts are the multiples of gcd(x, y) up to x + y
Time O(log min(x, y)), space O(1).
"""
from math import gcd


class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target > x + y:
            return False
        return target % gcd(x, y) == 0


if __name__ == "__main__":
    s = Solution()
    assert s.canMeasureWater(3, 5, 4)
    assert not s.canMeasureWater(2, 6, 5)
    assert s.canMeasureWater(1, 2, 3)
    print("lc365 ok")
