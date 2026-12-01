"""LeetCode 1365. How Many Numbers Are Smaller Than the Current Number (Easy)
Approach: Sort a copy; a value's first index in the sorted copy is how many numbers are smaller
Time O(n log n), space O(n).
"""


class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        first = {}
        for i, x in enumerate(sorted(nums)):
            first.setdefault(x, i)
        return [first[x] for x in nums]


if __name__ == "__main__":
    s = Solution()
    assert s.smallerNumbersThanCurrent([8, 1, 2, 2, 3]) == [4, 0, 1, 1, 3]
    assert s.smallerNumbersThanCurrent([7, 7, 7, 7]) == [0, 0, 0, 0]
    print("lc1365 ok")
