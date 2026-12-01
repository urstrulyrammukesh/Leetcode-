"""LeetCode 343. Integer Break (Medium)
Approach: dp[i] = best product for i (split at least once): try every first piece j and either
keep the rest whole (i - j) or break it further (dp[i - j]).
Time O(n^2), space O(n).
"""


class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[1] = 1
        for i in range(2, n + 1):
            for j in range(1, i):
                dp[i] = max(dp[i], j * max(i - j, dp[i - j]))
        return dp[n]


if __name__ == "__main__":
    s = Solution()
    assert s.integerBreak(2) == 1
    assert s.integerBreak(10) == 36
    assert s.integerBreak(3) == 2
    assert s.integerBreak(58) == 1549681956
    print("lc343 ok")
