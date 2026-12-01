"""LeetCode 2508. Add Edges to Make Degrees of All Nodes Even (Hard)
Approach: Only 0, 2 or 4 odd-degree nodes can be fixed with two edges; check the possible pairings against existing edges
Time O(n + e), space O(n + e).
"""
from collections import defaultdict


class Solution:
    def isPossible(self, n: int, edges: list[list[int]]) -> bool:
        adj = defaultdict(set)
        for a, b in edges:
            adj[a].add(b)
            adj[b].add(a)
        odd = [v for v in range(1, n + 1) if len(adj[v]) % 2]
        if not odd:
            return True
        if len(odd) == 2:
            a, b = odd
            if b not in adj[a]:
                return True
            return any(c not in adj[a] and c not in adj[b] for c in range(1, n + 1) if c != a and c != b)
        if len(odd) == 4:
            a, b, c, d = odd

            def ok(x, y):
                return y not in adj[x]

            return (ok(a, b) and ok(c, d)) or (ok(a, c) and ok(b, d)) or (ok(a, d) and ok(b, c))
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.isPossible(5, [[1, 2], [2, 3], [3, 4], [4, 2], [1, 4], [2, 5]])
    assert s.isPossible(4, [[1, 2], [3, 4]])
    assert not s.isPossible(4, [[1, 2], [1, 3], [1, 4]])
    print("lc2508 ok")
