"""LeetCode 462. Minimum Moves to Equal Array Elements II (Medium)
Approach: The median minimises the sum of absolute differences
Time O(n log n), space O(n).
"""


class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums = sorted(nums)
        median = nums[len(nums) // 2]
        return sum(abs(x - median) for x in nums)


if __name__ == "__main__":
    s = Solution()
    assert s.minMoves2([1, 2, 3]) == 2
    assert s.minMoves2([1, 10, 2, 9]) == 16
    print("lc462 ok")
