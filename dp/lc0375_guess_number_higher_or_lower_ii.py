"""LeetCode 375. Guess Number Higher or Lower II (Medium)
Approach: Interval DP: cost[lo][hi] = min over guesses x of x + max(cost of the left part, cost of the right part)
Time O(n^3), space O(n^2).
"""


class Solution:
    def getMoneyAmount(self, n: int) -> int:
        dp = [[0] * (n + 2) for _ in range(n + 2)]
        for length in range(2, n + 1):
            for lo in range(1, n - length + 2):
                hi = lo + length - 1
                dp[lo][hi] = min(x + max(dp[lo][x - 1], dp[x + 1][hi]) for x in range(lo, hi + 1))
        return dp[1][n]


if __name__ == "__main__":
    s = Solution()
    assert s.getMoneyAmount(10) == 16
    assert s.getMoneyAmount(1) == 0
    assert s.getMoneyAmount(2) == 1
    print("lc375 ok")
