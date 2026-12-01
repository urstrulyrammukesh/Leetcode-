"""LeetCode 877. Stone Game (Medium)
Approach: Interval DP on the score difference: best(i, j) = max(piles[i] - best(i+1, j), piles[j] - best(i, j-1))
Time O(n^2), space O(n).
"""


class Solution:
    def stoneGame(self, piles: list[int]) -> bool:
        n = len(piles)
        dp = piles[:]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                dp[j] = max(piles[i] - dp[j], piles[j] - dp[j - 1])
        return dp[n - 1] > 0


if __name__ == "__main__":
    s = Solution()
    assert s.stoneGame([5, 3, 4, 5])
    assert s.stoneGame([3, 7, 2, 3])
    print("lc877 ok")
