"""LeetCode 633. Sum of Square Numbers (Medium)
Approach: Two pointers a = 0 and b = isqrt(c), moving towards each other by comparing a^2 + b^2 with c
Time O(sqrt c), space O(1).
"""
from math import isqrt


class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, isqrt(c)
        while a <= b:
            s = a * a + b * b
            if s == c:
                return True
            if s < c:
                a += 1
            else:
                b -= 1
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.judgeSquareSum(5)
    assert not s.judgeSquareSum(3)
    assert s.judgeSquareSum(0)
    print("lc633 ok")
