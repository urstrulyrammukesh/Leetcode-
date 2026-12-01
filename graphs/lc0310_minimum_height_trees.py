"""LeetCode 310. Minimum Height Trees (Medium)
Approach: Peel leaves layer by layer (topological trimming); the last one or two nodes are the centers
Time O(n), space O(n).
"""
from collections import defaultdict


class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        if n <= 2:
            return list(range(n))
        graph = defaultdict(set)
        for a, b in edges:
            graph[a].add(b)
            graph[b].add(a)
        leaves = [v for v in range(n) if len(graph[v]) == 1]
        remaining = n
        while remaining > 2:
            remaining -= len(leaves)
            nxt = []
            for leaf in leaves:
                nb = graph[leaf].pop()
                graph[nb].discard(leaf)
                if len(graph[nb]) == 1:
                    nxt.append(nb)
            leaves = nxt
        return leaves


if __name__ == "__main__":
    s = Solution()
    assert s.findMinHeightTrees(4, [[1, 0], [1, 2], [1, 3]]) == [1]
    assert sorted(s.findMinHeightTrees(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]
    assert s.findMinHeightTrees(1, []) == [0]
    print("lc310 ok")
