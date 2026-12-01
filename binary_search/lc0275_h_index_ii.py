"""LeetCode 275. H-Index II (Medium)
Approach: Binary search the first index i with citations[i] >= n - i; the answer is n - i
Time O(log n), space O(1).
"""


class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if citations[mid] >= n - mid:
                hi = mid
            else:
                lo = mid + 1
        return n - lo


if __name__ == "__main__":
    s = Solution()
    assert s.hIndex([0, 1, 3, 5, 6]) == 3
    assert s.hIndex([1, 2, 100]) == 2
    assert s.hIndex([0]) == 0
    print("lc275 ok")
