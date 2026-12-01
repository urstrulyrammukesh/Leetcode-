"""LeetCode 514. Freedom Trail (Hard)
Approach: DP over key letters: for each ring position holding the letter, cheapest rotation from any position used for the previous letter
Time O(len(key) * n^2), space O(n).
"""
from collections import defaultdict


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        n = len(ring)
        where = defaultdict(list)
        for i, ch in enumerate(ring):
            where[ch].append(i)
        cost = {0: 0}
        for ch in key:
            nxt = {}
            for j in where[ch]:
                nxt[j] = min(c + min(abs(i - j), n - abs(i - j)) for i, c in cost.items())
            cost = nxt
        return min(cost.values()) + len(key)


if __name__ == "__main__":
    s = Solution()
    assert s.findRotateSteps("godding", "gd") == 4
    assert s.findRotateSteps("godding", "godding") == 13
    print("lc514 ok")
