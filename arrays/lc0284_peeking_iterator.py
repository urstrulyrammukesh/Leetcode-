"""LeetCode 284. Peeking Iterator (Medium)
Approach: Always read one element ahead and cache it, so peek() returns the cache and next() returns it and reads the following one
Time O(1) per call, space O(1).
"""


class PeekingIterator:
    def __init__(self, iterator):
        self.it = iterator
        self._has = iterator.hasNext()
        self._next = iterator.next() if self._has else None

    def peek(self):
        return self._next

    def next(self):
        v = self._next
        self._has = self.it.hasNext()
        self._next = self.it.next() if self._has else None
        return v

    def hasNext(self):
        return self._has


if __name__ == "__main__":
    class Iterator:
        def __init__(self, nums):
            self.nums, self.i = nums, 0
        def hasNext(self):
            return self.i < len(self.nums)
        def next(self):
            self.i += 1
            return self.nums[self.i - 1]
    p = PeekingIterator(Iterator([1, 2, 3]))
    assert p.next() == 1 and p.peek() == 2 and p.next() == 2 and p.next() == 3 and not p.hasNext()
    print("lc284 ok")
