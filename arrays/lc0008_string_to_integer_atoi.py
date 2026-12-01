"""LeetCode 8. String to Integer (atoi) (Medium)
Approach: Skip leading spaces, read an optional sign, then read digits until a non-digit;
clamp the result to the 32-bit signed range.
Time O(n), space O(1).
"""


class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX, INT_MIN = 2**31 - 1, -(2**31)
        i, n = 0, len(s)
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        value = 0
        while i < n and s[i].isdigit():
            value = value * 10 + int(s[i])
            i += 1
        value *= sign
        return max(INT_MIN, min(INT_MAX, value))


if __name__ == "__main__":
    s = Solution()
    assert s.myAtoi("42") == 42
    assert s.myAtoi("   -042") == -42
    assert s.myAtoi("1337c0d3") == 1337
    assert s.myAtoi("0-1") == 0
    assert s.myAtoi("words and 987") == 0
    assert s.myAtoi("-91283472332") == -(2**31)
    assert s.myAtoi("91283472332") == 2**31 - 1
    assert s.myAtoi("") == 0
    print("lc8 ok")
