"""LeetCode 436. Find Right Interval (Medium)
Approach: Sort the starts with their indexes; for each end, binary search the first start >= end
Time O(n log n), space O(n).
"""
import bisect


class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        starts = sorted((s, i) for i, (s, _) in enumerate(intervals))
        keys = [s for s, _ in starts]
        out = []
        for _, end in intervals:
            j = bisect.bisect_left(keys, end)
            out.append(starts[j][1] if j < len(starts) else -1)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.findRightInterval([[1, 2]]) == [-1]
    assert s.findRightInterval([[3, 4], [2, 3], [1, 2]]) == [-1, 0, 1]
    assert s.findRightInterval([[1, 4], [2, 3], [3, 4]]) == [-1, 2, -1]
    print("lc436 ok")
