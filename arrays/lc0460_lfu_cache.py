"""LeetCode 460. LFU Cache (Hard)
Approach: key -> value and key -> frequency, plus frequency -> OrderedDict of keys (oldest first); track the minimum frequency for O(1) eviction
Time O(1) per call, space O(capacity).
"""
from collections import defaultdict, OrderedDict


class LFUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.kv, self.freq = {}, {}
        self.groups = defaultdict(OrderedDict)
        self.minf = 0

    def _touch(self, key):
        f = self.freq[key]
        del self.groups[f][key]
        if not self.groups[f]:
            del self.groups[f]
            if self.minf == f:
                self.minf += 1
        self.freq[key] = f + 1
        self.groups[f + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        self._touch(key)
        return self.kv[key]

    def put(self, key: int, value: int) -> None:
        if self.cap <= 0:
            return
        if key in self.kv:
            self.kv[key] = value
            self._touch(key)
            return
        if len(self.kv) >= self.cap:
            old, _ = self.groups[self.minf].popitem(last=False)
            if not self.groups[self.minf]:
                del self.groups[self.minf]
            del self.kv[old], self.freq[old]
        self.kv[key] = value
        self.freq[key] = 1
        self.groups[1][key] = None
        self.minf = 1


if __name__ == "__main__":
    c = LFUCache(2)
    c.put(1, 1); c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)
    assert c.get(2) == -1 and c.get(3) == 3
    c.put(4, 4)
    assert c.get(1) == -1 and c.get(3) == 3 and c.get(4) == 4
    print("lc460 ok")
