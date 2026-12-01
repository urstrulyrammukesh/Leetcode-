"""LeetCode 319. Bulb Switcher (Medium)
Approach: Bulb i is toggled once per divisor; only perfect squares have an odd number of divisors, so count squares <= n
Time O(1), space O(1).
"""
from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)


if __name__ == "__main__":
    s = Solution()
    assert s.bulbSwitch(3) == 1
    assert s.bulbSwitch(0) == 0
    assert s.bulbSwitch(1) == 1
    assert s.bulbSwitch(16) == 4
    print("lc319 ok")
