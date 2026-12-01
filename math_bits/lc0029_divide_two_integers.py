"""LeetCode 29. Divide Two Integers (Medium)
Approach: Without * or /: for each bit from 31 down, if divisor << bit still fits in what is
left of the dividend, subtract it and add 1 << bit to the quotient. Clamp the one overflow case.
Time O(32), space O(1).
"""


class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -(2**31)
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        for bit in range(31, -1, -1):
            if (b << bit) <= a:
                a -= b << bit
                quotient += 1 << bit
        return -quotient if negative else quotient


if __name__ == "__main__":
    s = Solution()
    assert s.divide(10, 3) == 3
    assert s.divide(7, -3) == -2
    assert s.divide(-2147483648, -1) == 2147483647
    assert s.divide(-2147483648, 1) == -2147483648
    assert s.divide(0, 5) == 0
    assert s.divide(1, 1) == 1
    print("lc29 ok")
