"""LeetCode 349. Intersection of Two Arrays (Easy)
Approach: Set intersection keeps every value that is in both arrays, once.
Time O(m + n), space O(m + n).
"""


class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        return list(set(nums1) & set(nums2))


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert sorted(s.intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert s.intersection([1], [2]) == []
    print("lc349 ok")
