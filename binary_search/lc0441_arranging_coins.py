"""LeetCode 441. Arranging Coins (Easy)
Approach: Largest k with k(k+1)/2 <= n, solved directly: k = (isqrt(8n + 1) - 1) // 2
Time O(1), space O(1).
"""
from math import isqrt


class Solution:
    def arrangeCoins(self, n: int) -> int:
        return (isqrt(8 * n + 1) - 1) // 2


if __name__ == "__main__":
    s = Solution()
    assert s.arrangeCoins(5) == 2
    assert s.arrangeCoins(8) == 3
    assert s.arrangeCoins(1) == 1
    print("lc441 ok")
