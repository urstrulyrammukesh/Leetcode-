"""LeetCode 376. Wiggle Subsequence (Medium)
Approach: up = longest wiggle ending with a rise, down = ending with a fall. A rise extends the
best fall-ending sequence and vice versa; equal neighbours change nothing.
Time O(n), space O(1).
"""


class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        up = down = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                up = down + 1
            elif nums[i] < nums[i - 1]:
                down = up + 1
        return max(up, down)


if __name__ == "__main__":
    s = Solution()
    assert s.wiggleMaxLength([1, 7, 4, 9, 2, 5]) == 6
    assert s.wiggleMaxLength([1, 17, 5, 10, 13, 15, 10, 5, 16, 8]) == 7
    assert s.wiggleMaxLength([1, 2, 3, 4, 5, 6, 7, 8, 9]) == 2
    assert s.wiggleMaxLength([0, 0]) == 1
    print("lc376 ok")
