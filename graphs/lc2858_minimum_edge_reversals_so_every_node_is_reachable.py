"""LeetCode 2858. Minimum Edge Reversals So Every Node Is Reachable (Hard)
Approach: Rerooting: count reversals for root 0 with one BFS; moving the root across an edge changes the answer by +1 or -1
Time O(n), space O(n).
"""


class Solution:
    def minEdgeReversals(self, n: int, edges: list[list[int]]) -> list[int]:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append((v, 0))
            adj[v].append((u, 1))
        order, parent, seen = [0], [-1] * n, [False] * n
        seen[0] = True
        base = 0
        for u in order:
            for v, w in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    base += w
                    order.append(v)
        ans = [0] * n
        ans[0] = base
        cost = {}
        for u in range(n):
            for v, w in adj[u]:
                cost[(u, v)] = w
        for v in order[1:]:
            u = parent[v]
            ans[v] = ans[u] + (1 if cost[(u, v)] == 0 else -1)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.minEdgeReversals(4, [[2, 0], [2, 1], [1, 3]]) == [1, 1, 0, 2]
    assert s.minEdgeReversals(3, [[1, 2], [2, 0]]) == [2, 0, 1]
    print("lc2858 ok")
