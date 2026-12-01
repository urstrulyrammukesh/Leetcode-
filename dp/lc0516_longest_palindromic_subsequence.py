"""LeetCode 516. Longest Palindromic Subsequence (Medium)
Approach: Interval DP: equal ends add 2 to the inside, else drop one end; one row of memory going from the right
Time O(n^2), space O(n).
"""


class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [0] * n
        for i in range(n - 1, -1, -1):
            dp[i] = 1
            prev = 0
            for j in range(i + 1, n):
                old = dp[j]
                if s[i] == s[j]:
                    dp[j] = prev + 2
                else:
                    dp[j] = max(dp[j], dp[j - 1])
                prev = old
        return dp[n - 1]


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindromeSubseq("bbbab") == 4
    assert s.longestPalindromeSubseq("cbbd") == 2
    assert s.longestPalindromeSubseq("a") == 1
    print("lc516 ok")
