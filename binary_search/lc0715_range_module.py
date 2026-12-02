"""LeetCode 715. Range Module (Hard)
Approach: Keep a sorted flat list of interval boundaries; the parity of a bisect position tells if a point is inside a tracked range
Time O(n) per add/remove (list splice), O(log n) per query; space O(n).
"""
import bisect


class RangeModule:
    def __init__(self):
        self.a = []

    def addRange(self, left: int, right: int) -> None:
        i = bisect.bisect_left(self.a, left)
        j = bisect.bisect_right(self.a, right)
        self.a[i:j] = ([left] if i % 2 == 0 else []) + ([right] if j % 2 == 0 else [])

    def queryRange(self, left: int, right: int) -> bool:
        i = bisect.bisect_right(self.a, left)
        j = bisect.bisect_left(self.a, right)
        return i == j and i % 2 == 1

    def removeRange(self, left: int, right: int) -> None:
        i = bisect.bisect_left(self.a, left)
        j = bisect.bisect_right(self.a, right)
        self.a[i:j] = ([left] if i % 2 == 1 else []) + ([right] if j % 2 == 1 else [])


if __name__ == "__main__":
    r = RangeModule()
    r.addRange(10, 20); r.removeRange(14, 16)
    assert r.queryRange(10, 14) is True and r.queryRange(13, 15) is False and r.queryRange(16, 17) is True
    print("lc715 ok")
