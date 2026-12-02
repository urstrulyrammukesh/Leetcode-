"""LeetCode 381. Insert Delete GetRandom O(1) - Duplicates allowed (Hard)
Approach: Values in a list + for each value a set of its indexes; delete by moving the last element into the removed slot
Time O(1) average per call, space O(n).
"""
import random
from collections import defaultdict


class RandomizedCollection:
    def __init__(self):
        self.vals = []
        self.pos = defaultdict(set)

    def insert(self, val: int) -> bool:
        self.pos[val].add(len(self.vals))
        self.vals.append(val)
        return len(self.pos[val]) == 1

    def remove(self, val: int) -> bool:
        if not self.pos[val]:
            return False
        i = self.pos[val].pop()
        last = self.vals[-1]
        self.vals[i] = last
        self.pos[last].add(i)
        self.pos[last].discard(len(self.vals) - 1)
        self.vals.pop()
        return True

    def getRandom(self) -> int:
        return random.choice(self.vals)


if __name__ == "__main__":
    c = RandomizedCollection()
    assert c.insert(1) is True and c.insert(1) is False and c.insert(2) is True
    assert c.getRandom() in (1, 2)
    assert c.remove(1) is True and sorted(c.vals) == [1, 2]
    assert c.remove(1) is True and c.remove(1) is False and c.vals == [2]
    print("lc381 ok")
