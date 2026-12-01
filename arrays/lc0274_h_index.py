"""LeetCode 274. H-Index (Medium)
Approach: Counting sort. Bucket the citation counts (anything above n goes in bucket n), then walk
from n down, adding up papers, until at least h papers have h or more citations.
Time O(n), space O(n).
"""


class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        buckets = [0] * (n + 1)
        for c in citations:
            buckets[min(c, n)] += 1
        papers = 0
        for h in range(n, -1, -1):
            papers += buckets[h]
            if papers >= h:
                return h
        return 0


if __name__ == "__main__":
    s = Solution()
    assert s.hIndex([3, 0, 6, 1, 5]) == 3
    assert s.hIndex([1, 3, 1]) == 1
    assert s.hIndex([0, 0]) == 0
    assert s.hIndex([100]) == 1
    assert s.hIndex([4, 4, 4, 4]) == 4
    print("lc274 ok")
