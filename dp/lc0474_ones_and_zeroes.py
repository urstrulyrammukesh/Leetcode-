"""LeetCode 474. Ones and Zeroes (Medium)
Approach: 0/1 knapsack with two capacities (zeros, ones); loop capacities downward so each string is used once
Time O(len(strs) * m * n), space O(m * n).
"""


class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for s in strs:
            zeros, ones = s.count("0"), s.count("1")
            for i in range(m, zeros - 1, -1):
                for j in range(n, ones - 1, -1):
                    dp[i][j] = max(dp[i][j], dp[i - zeros][j - ones] + 1)
        return dp[m][n]


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxForm(["10", "0001", "111001", "1", "0"], 5, 3) == 4
    assert s.findMaxForm(["10", "0", "1"], 1, 1) == 2
    print("lc474 ok")
