"""LeetCode 442. Find All Duplicates in an Array (Medium)
Approach: Values are 1..n, so use the array itself as a "seen" table: for each value v, flip the
sign at index |v| - 1. Finding it already negative means v was seen before.
Time O(n), space O(1) besides the output.
"""


class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        out = []
        for v in nums:
            i = abs(v) - 1
            if nums[i] < 0:
                out.append(abs(v))
            else:
                nums[i] = -nums[i]
        return out


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) == [2, 3]
    assert s.findDuplicates([1, 1, 2]) == [1]
    assert s.findDuplicates([1]) == []
    print("lc442 ok")
