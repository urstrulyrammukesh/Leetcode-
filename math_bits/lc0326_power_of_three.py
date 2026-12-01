"""LeetCode 326. Power of Three (Easy)
Approach: 3^19 = 1162261467 is the biggest power of 3 in a 32-bit int, and 3 is prime, so n is a
power of three exactly when n > 0 and it divides 3^19.
Time O(1), space O(1).
"""


class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        return n > 0 and 1162261467 % n == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isPowerOfThree(27)
    assert s.isPowerOfThree(1)
    assert not s.isPowerOfThree(0)
    assert not s.isPowerOfThree(-1)
    assert not s.isPowerOfThree(45)
    assert all(s.isPowerOfThree(3**k) for k in range(20))
    print("lc326 ok")
