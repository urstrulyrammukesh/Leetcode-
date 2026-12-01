"""LeetCode 486. Predict the Winner (Medium)
Approach: Interval DP on the score difference: best(i, j) = max(nums[i] - best(i+1, j), nums[j] - best(i, j-1))
Time O(n^2), space O(n).
"""


class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        n = len(nums)
        dp = nums[:]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                dp[j] = max(nums[i] - dp[j], nums[j] - dp[j - 1])
        return dp[n - 1] >= 0

    PredictTheWinner = predictTheWinner


if __name__ == "__main__":
    s = Solution()
    assert not s.predictTheWinner([1, 5, 2])
    assert s.predictTheWinner([1, 5, 233, 7])
    assert s.predictTheWinner([1])
    print("lc486 ok")
