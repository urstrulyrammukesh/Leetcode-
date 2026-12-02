"""LeetCode 352. Data Stream as Disjoint Intervals (Hard)
Approach: Store the numbers in a set; getIntervals() walks them in sorted order and merges consecutive values into ranges
Time O(1) add, O(n log n) getIntervals; space O(n).
"""


class SummaryRanges:
    def __init__(self):
        self.seen = set()

    def addNum(self, value: int) -> None:
        self.seen.add(value)

    def getIntervals(self) -> list[list[int]]:
        out = []
        for v in sorted(self.seen):
            if out and out[-1][1] + 1 == v:
                out[-1][1] = v
            else:
                out.append([v, v])
        return out


if __name__ == "__main__":
    r = SummaryRanges()
    r.addNum(1); assert r.getIntervals() == [[1, 1]]
    r.addNum(3); assert r.getIntervals() == [[1, 1], [3, 3]]
    r.addNum(7); r.addNum(2); assert r.getIntervals() == [[1, 3], [7, 7]]
    r.addNum(6); assert r.getIntervals() == [[1, 3], [6, 7]]
    print("lc352 ok")
