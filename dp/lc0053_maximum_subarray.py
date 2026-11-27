"""LeetCode 53. Maximum Subarray (Medium)
Approach: Kadane. The best subarray ending at x either extends the previous one or starts fresh at x.
Hinglish: agar pichla sum negative hai to usse chhod do, x se naya shuru karo; har step par best yaad rakho.
Time O(n), space O(1).
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = cur = nums[0]
        for x in nums[1:]:
            cur = max(x, cur + x)
            best = max(best, cur)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert s.maxSubArray([1]) == 1
    assert s.maxSubArray([5, 4, -1, 7, 8]) == 23
    assert s.maxSubArray([-3, -1, -2]) == -1
    print("lc53 ok")
