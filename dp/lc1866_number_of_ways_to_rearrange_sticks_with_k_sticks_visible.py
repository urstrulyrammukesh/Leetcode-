"""LeetCode 1866. Number of Ways to Rearrange Sticks With K Sticks Visible (Hard)
Approach: Place the shortest stick last: at the front it is visible (dp[n-1][k-1]), anywhere else hidden (n-1 ways x dp[n-1][k]); Stirling numbers
Time O(nk), space O(k).
"""


class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MOD = 10 ** 9 + 7
        dp = [1] + [0] * k
        for i in range(1, n + 1):
            for j in range(min(i, k), 0, -1):
                dp[j] = (dp[j - 1] + (i - 1) * dp[j]) % MOD
            dp[0] = 0
        return dp[k]


if __name__ == "__main__":
    s = Solution()
    assert s.rearrangeSticks(3, 2) == 3 and s.rearrangeSticks(5, 5) == 1 and s.rearrangeSticks(20, 11) == 647427950
    print("lc1866 ok")
