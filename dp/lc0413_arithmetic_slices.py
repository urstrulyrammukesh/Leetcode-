"""LeetCode 413. Arithmetic Slices (Medium)
Approach: If nums[i] continues the same difference, every arithmetic slice ending at i - 1 grows
by one, plus one new slice of length 3: run = run + 1. Add run to the total each step.
Time O(n), space O(1).
"""


class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        total = run = 0
        for i in range(2, len(nums)):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                run += 1
                total += run
            else:
                run = 0
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfArithmeticSlices([1, 2, 3, 4]) == 3
    assert s.numberOfArithmeticSlices([1]) == 0
    assert s.numberOfArithmeticSlices([1, 3, 5, 7, 9]) == 6
    assert s.numberOfArithmeticSlices([1, 2, 3, 8, 9, 10]) == 2
    print("lc413 ok")
