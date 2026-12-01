"""LeetCode 532. K-diff Pairs in an Array (Medium)
Approach: Count values; for k = 0 count values seen twice, else count x with x + k also present
Time O(n), space O(n).
"""
from collections import Counter


class Solution:
    def findPairs(self, nums: list[int], k: int) -> int:
        counts = Counter(nums)
        if k == 0:
            return sum(c > 1 for c in counts.values())
        return sum(x + k in counts for x in counts)


if __name__ == "__main__":
    s = Solution()
    assert s.findPairs([3, 1, 4, 1, 5], 2) == 2
    assert s.findPairs([1, 2, 3, 4, 5], 1) == 4
    assert s.findPairs([1, 3, 1, 5, 4], 0) == 1
    print("lc532 ok")
