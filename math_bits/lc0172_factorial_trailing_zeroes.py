"""LeetCode 172. Factorial Trailing Zeroes (Medium)
Approach: Each trailing zero needs a 5 (2s are plentiful). Count multiples of 5, 25, 125, ...
up to n: n // 5 + n // 25 + ...
Time O(log n), space O(1).
"""


class Solution:
    def trailingZeroes(self, n: int) -> int:
        zeros = 0
        while n:
            n //= 5
            zeros += n
        return zeros


if __name__ == "__main__":
    import math

    s = Solution()
    assert s.trailingZeroes(3) == 0
    assert s.trailingZeroes(5) == 1
    assert s.trailingZeroes(0) == 0
    for n in range(0, 200):
        text = str(math.factorial(n))
        assert s.trailingZeroes(n) == len(text) - len(text.rstrip("0"))
    print("lc172 ok")
