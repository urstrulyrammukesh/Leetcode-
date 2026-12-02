"""LeetCode 1202. Smallest String With Swaps (Medium)
Approach: Swaps are transitive, so every index in the same connected component
(union-find over the pairs) can hold any of that component's letters. Sort each
component's indices and letters, then place the smallest letters at the smallest indices.
Time O(n log n + p * a(n)), space O(n).
"""
from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = defaultdict(list)
        for i in range(len(s)):
            groups[find(i)].append(i)

        res = list(s)
        for idx in groups.values():
            for i, ch in zip(idx, sorted(s[i] for i in idx)):
                res[i] = ch
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert sol.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    assert sol.smallestStringWithSwaps("a", []) == "a"
    print("lc1202 ok")
