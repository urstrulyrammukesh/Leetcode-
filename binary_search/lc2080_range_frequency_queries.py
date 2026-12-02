"""LeetCode 2080. Range Frequency Queries (Medium)
Approach: Store the sorted positions of every value; a query is two binary searches in that value's list
Time O(n) build, O(log n) per query; space O(n).
"""
import bisect
from collections import defaultdict


class RangeFreqQuery:
    def __init__(self, arr: list[int]):
        self.pos = defaultdict(list)
        for i, x in enumerate(arr):
            self.pos[x].append(i)

    def query(self, left: int, right: int, value: int) -> int:
        p = self.pos.get(value, [])
        return bisect.bisect_right(p, right) - bisect.bisect_left(p, left)


if __name__ == "__main__":
    q = RangeFreqQuery([12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56])
    assert q.query(1, 2, 4) == 1 and q.query(0, 11, 33) == 2 and q.query(0, 11, 99) == 0
    print("lc2080 ok")
