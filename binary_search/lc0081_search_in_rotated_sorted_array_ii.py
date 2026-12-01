"""LeetCode 81. Search in Rotated Sorted Array II (Medium)
Approach: Binary search as in problem 33; when nums[lo], nums[mid] and nums[hi] are all equal we
can't tell which half is sorted, so shrink both ends by one and try again.
Time O(log n) on average, O(n) in the worst case (many duplicates), space O(1).
"""


class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return True
            if nums[lo] == nums[mid] == nums[hi]:
                lo += 1
                hi -= 1
            elif nums[lo] <= nums[mid]:  # left half is sorted
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:  # right half is sorted
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.search([2, 5, 6, 0, 0, 1, 2], 0)
    assert not s.search([2, 5, 6, 0, 0, 1, 2], 3)
    assert s.search([1, 0, 1, 1, 1], 0)
    assert s.search([1, 1, 1, 1, 1, 1, 2, 1, 1, 1], 2)
    assert not s.search([1], 0)
    print("lc81 ok")
