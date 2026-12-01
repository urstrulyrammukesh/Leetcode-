"""LeetCode 231. Power of Two (Easy)
Approach: A power of two has exactly one 1 bit, so n & (n - 1) clears it to 0 (and n must be > 0).
Time O(1), space O(1).
"""


class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and n & (n - 1) == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isPowerOfTwo(1)
    assert s.isPowerOfTwo(16)
    assert not s.isPowerOfTwo(3)
    assert not s.isPowerOfTwo(0)
    assert not s.isPowerOfTwo(-16)
    assert s.isPowerOfTwo(2**30)
    print("lc231 ok")
