"""LeetCode 540. Single Element in a Sorted Array (Medium)
Approach: Before the single element, pairs start at even indexes; after it, at odd ones.
Binary search on even mids: if nums[mid] == nums[mid + 1] the single one is to the right.
Hinglish: single element se pehle har pair even index se shuru hota hai; ye pattern toot-ta hai wahi answer hai.
Time O(log n), space O(1).
"""


class Solution:
    def singleNonDuplicate(self, nums: list[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if mid % 2:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                lo = mid + 2
            else:
                hi = mid
        return nums[lo]


if __name__ == "__main__":
    s = Solution()
    assert s.singleNonDuplicate([1, 1, 2, 3, 3, 4, 4, 8, 8]) == 2
    assert s.singleNonDuplicate([3, 3, 7, 7, 10, 11, 11]) == 10
    assert s.singleNonDuplicate([1]) == 1
    assert s.singleNonDuplicate([1, 1, 2]) == 2
    assert s.singleNonDuplicate([0, 1, 1]) == 0
    print("lc540 ok")
