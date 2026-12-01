"""LeetCode 171. Excel Sheet Column Number (Easy)
Approach: Read the title as a base-26 number whose digits are A=1 .. Z=26.
Time O(n), space O(1).
"""


class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        number = 0
        for ch in columnTitle:
            number = number * 26 + (ord(ch) - ord("A") + 1)
        return number


if __name__ == "__main__":
    s = Solution()
    assert s.titleToNumber("A") == 1
    assert s.titleToNumber("AB") == 28
    assert s.titleToNumber("ZY") == 701
    assert s.titleToNumber("FXSHRXW") == 2147483647
    print("lc171 ok")
