"""LeetCode 454. 4Sum II (Medium)
Approach: Meet in the middle: count every sum a + b from the first two arrays, then for every
c + d from the other two look up how many pairs give -(c + d).
Time O(n^2), space O(n^2).
"""
from collections import Counter


class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        sums = Counter(a + b for a in nums1 for b in nums2)
        return sum(sums[-(c + d)] for c in nums3 for d in nums4)


if __name__ == "__main__":
    s = Solution()
    assert s.fourSumCount([1, 2], [-2, -1], [-1, 2], [0, 2]) == 2
    assert s.fourSumCount([0], [0], [0], [0]) == 1
    assert s.fourSumCount([1], [1], [1], [1]) == 0
    print("lc454 ok")
