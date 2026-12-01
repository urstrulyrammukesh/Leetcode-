"""LeetCode 350. Intersection of Two Arrays II (Easy)
Approach: Count the values of one array, then walk the other and keep a value while its count
is still positive (so each value appears as many times as in both arrays).
Time O(m + n), space O(min(m, n)).
"""
from collections import Counter


class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        counts = Counter(nums1)
        out = []
        for x in nums2:
            if counts[x] > 0:
                counts[x] -= 1
                out.append(x)
        return out


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(s.intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    assert s.intersect([1, 1], [2]) == []
    print("lc350 ok")
