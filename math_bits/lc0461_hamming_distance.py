"""LeetCode 461. Hamming Distance (Easy)
Approach: Count the set bits of x XOR y
Time O(1), space O(1).
"""


class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        return bin(x ^ y).count("1")


if __name__ == "__main__":
    s = Solution()
    assert s.hammingDistance(1, 4) == 2
    assert s.hammingDistance(3, 1) == 1
    print("lc461 ok")
