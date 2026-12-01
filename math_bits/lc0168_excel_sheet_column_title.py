"""LeetCode 168. Excel Sheet Column Title (Easy)
Approach: Base 26 with digits 1..26 instead of 0..25: subtract 1 before each divmod, so 26 is
"Z" and 27 is "AA".
Time O(log n), space O(log n).
"""


class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        out = []
        while columnNumber:
            columnNumber, r = divmod(columnNumber - 1, 26)
            out.append(chr(ord("A") + r))
        return "".join(reversed(out))


if __name__ == "__main__":
    s = Solution()
    assert s.convertToTitle(1) == "A"
    assert s.convertToTitle(26) == "Z"
    assert s.convertToTitle(28) == "AB"
    assert s.convertToTitle(701) == "ZY"
    assert s.convertToTitle(2147483647) == "FXSHRXW"
    print("lc168 ok")
