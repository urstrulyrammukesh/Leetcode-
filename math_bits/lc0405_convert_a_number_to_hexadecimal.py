"""LeetCode 405. Convert a Number to Hexadecimal (Easy)
Approach: Mask to 32 bits (two's complement) and read 4 bits at a time
Time O(1), space O(1).
"""


class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        num &= 0xFFFFFFFF
        digits = "0123456789abcdef"
        out = []
        while num:
            out.append(digits[num & 15])
            num >>= 4
        return "".join(reversed(out))


if __name__ == "__main__":
    s = Solution()
    assert s.toHex(26) == "1a"
    assert s.toHex(-1) == "ffffffff"
    assert s.toHex(0) == "0"
    print("lc405 ok")
