"""LeetCode 342. Power of Four (Easy)
Approach: A power of two (one set bit) whose bit sits at an even position (mask 0x55555555)
Time O(1), space O(1).
"""


class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0


if __name__ == "__main__":
    s = Solution()
    assert s.isPowerOfFour(16)
    assert not s.isPowerOfFour(5)
    assert s.isPowerOfFour(1)
    assert not s.isPowerOfFour(8)
    print("lc342 ok")
