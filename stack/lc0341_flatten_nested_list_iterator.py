"""LeetCode 341. Flatten Nested List Iterator (Medium)
Approach: Keep a stack of items in reverse order; hasNext() unpacks lists on top until an integer is on top
Time O(1) amortized per call, space O(depth + width).
"""


class NestedIterator:
    def __init__(self, nestedList):
        self.stack = list(reversed(nestedList))

    def next(self) -> int:
        return self.stack.pop().getInteger()

    def hasNext(self) -> bool:
        while self.stack:
            top = self.stack[-1]
            if top.isInteger():
                return True
            self.stack.pop()
            self.stack.extend(reversed(top.getList()))
        return False


if __name__ == "__main__":
    class NI:
        def __init__(self, v):
            self.v = v
        def isInteger(self):
            return isinstance(self.v, int)
        def getInteger(self):
            return self.v
        def getList(self):
            return [NI(x) for x in self.v]
    it = NestedIterator([NI([1, 1]), NI(2), NI([1, 1])])
    out = []
    while it.hasNext():
        out.append(it.next())
    assert out == [1, 1, 2, 1, 1]
    it = NestedIterator([NI([]), NI([[]]), NI(1), NI([4, [6]])])
    out = []
    while it.hasNext():
        out.append(it.next())
    assert out == [1, 4, 6]
    print("lc341 ok")
