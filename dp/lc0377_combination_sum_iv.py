"""LeetCode 377. Combination Sum IV (Medium)
Approach: Order matters, so dp[t] = number of sequences that sum to t = sum of dp[t - x] over
every number x (the last number of the sequence). dp[0] = 1.
Time O(target * n), space O(target).
"""


class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        dp = [1] + [0] * target
        for t in range(1, target + 1):
            for x in nums:
                if x <= t:
                    dp[t] += dp[t - x]
        return dp[target]


if __name__ == "__main__":
    s = Solution()
    assert s.combinationSum4([1, 2, 3], 4) == 7
    assert s.combinationSum4([9], 3) == 0
    assert s.combinationSum4([2], 4) == 1
    print("lc377 ok")
