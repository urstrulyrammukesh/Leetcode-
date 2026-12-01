"""LeetCode 396. Rotate Function (Medium)
Approach: F(k) = F(k-1) + sum(nums) - n * nums[n-k], so every rotation is O(1) from the previous one
Time O(n), space O(1).
"""


class Solution:
    def maxRotateFunction(self, nums: list[int]) -> int:
        n, total = len(nums), sum(nums)
        f = sum(i * x for i, x in enumerate(nums))
        best = f
        for k in range(1, n):
            f += total - n * nums[n - k]
            best = max(best, f)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxRotateFunction([4, 3, 2, 6]) == 26
    assert s.maxRotateFunction([100]) == 0
    print("lc396 ok")
