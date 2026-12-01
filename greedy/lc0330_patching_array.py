"""LeetCode 330. Patching Array (Hard)
Approach: Track the range [1, reach] we can already make; use the next number if it is <= reach+1, else patch reach+1
Time O(len(nums) + log n), space O(1).
"""


class Solution:
    def minPatches(self, nums: list[int], n: int) -> int:
        reach, i, patches = 0, 0, 0
        while reach < n:
            if i < len(nums) and nums[i] <= reach + 1:
                reach += nums[i]
                i += 1
            else:
                reach += reach + 1
                patches += 1
        return patches


if __name__ == "__main__":
    s = Solution()
    assert s.minPatches([1, 3], 6) == 1
    assert s.minPatches([1, 5, 10], 20) == 2
    assert s.minPatches([1, 2, 2], 5) == 0
    print("lc330 ok")
