"""LeetCode 1887. Reduction Operations to Make the Array Elements Equal (Medium)
Approach: Sort; each element costs as many operations as there are distinct smaller values
Time O(n log n), space O(n).
"""


class Solution:
    def reductionOperations(self, nums: list[int]) -> int:
        nums = sorted(nums)
        ops = steps = 0
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                steps += 1
            ops += steps
        return ops


if __name__ == "__main__":
    s = Solution()
    assert s.reductionOperations([5, 1, 3]) == 3
    assert s.reductionOperations([1, 1, 1]) == 0
    assert s.reductionOperations([1, 1, 2, 2, 3]) == 4
    print("lc1887 ok")
