"""LeetCode 16. 3Sum Closest (Medium)
Approach: Sort, fix one number, then move two pointers inward on the rest, keeping the sum
closest to the target; an exact match can stop early.
Time O(n^2), space O(1) besides sorting.
"""


class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums = sorted(nums)
        best = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            lo, hi = i + 1, len(nums) - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if abs(total - target) < abs(best - target):
                    best = total
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    return total
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.threeSumClosest([-1, 2, 1, -4], 1) == 2
    assert s.threeSumClosest([0, 0, 0], 1) == 0
    assert s.threeSumClosest([1, 1, 1, 0], -100) == 2
    assert s.threeSumClosest([4, 0, 5, -5, 3, 3, 0, -4, -5], -2) == -2
    print("lc16 ok")
