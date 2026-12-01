"""LeetCode 2203. Minimum Weighted Subgraph With the Required Paths (Hard)
Approach: Dijkstra from src1, from src2, and from dest on the reversed graph; the paths meet at some node m, so minimise the three distances to m
Time O((n + e) log n), space O(n + e).
"""
import heapq


class Solution:
    def minimumWeight(self, n: int, edges: list[list[int]], src1: int, src2: int, dest: int) -> int:
        inf = float("inf")
        g = [[] for _ in range(n)]
        rg = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            rg[v].append((u, w))

        def dijkstra(adj, s):
            dist = [inf] * n
            dist[s] = 0
            heap = [(0, s)]
            while heap:
                d, u = heapq.heappop(heap)
                if d > dist[u]:
                    continue
                for v, w in adj[u]:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(heap, (d + w, v))
            return dist

        a, b, c = dijkstra(g, src1), dijkstra(g, src2), dijkstra(rg, dest)
        best = min(a[i] + b[i] + c[i] for i in range(n))
        return -1 if best == inf else best


if __name__ == "__main__":
    s = Solution()
    edges = [[0, 2, 2], [0, 5, 6], [1, 0, 3], [1, 4, 5], [2, 1, 1], [2, 3, 3], [2, 3, 4], [3, 4, 2], [4, 5, 1]]
    assert s.minimumWeight(6, edges, 0, 1, 5) == 9
    assert s.minimumWeight(3, [[0, 1, 1], [2, 1, 1]], 0, 1, 2) == -1
    print("lc2203 ok")
