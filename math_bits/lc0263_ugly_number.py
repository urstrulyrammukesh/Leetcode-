"""LeetCode 263. Ugly Number (Easy)
Approach: Divide out every factor of 2, 3 and 5; an ugly number ends at 1. Zero and negatives
are not ugly.
Time O(log n), space O(1).
"""


class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        for p in (2, 3, 5):
            while n % p == 0:
                n //= p
        return n == 1


if __name__ == "__main__":
    s = Solution()
    assert s.isUgly(6)
    assert s.isUgly(1)
    assert not s.isUgly(14)
    assert not s.isUgly(0)
    assert not s.isUgly(-6)
    print("lc263 ok")
