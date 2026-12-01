"""LeetCode 2642. Design Graph With Shortest Path Calculator (Hard)
Approach: Keep an adjacency list; each query runs Dijkstra and stops as soon as the target is popped
Time O((n + e) log n) per query, space O(n + e).
"""
import heapq


class Graph:
    def __init__(self, n: int, edges: list[list[int]]):
        self.g = [[] for _ in range(n)]
        for u, v, w in edges:
            self.g[u].append((v, w))

    def addEdge(self, edge: list[int]) -> None:
        u, v, w = edge
        self.g[u].append((v, w))

    def shortestPath(self, node1: int, node2: int) -> int:
        inf = float("inf")
        dist = {node1: 0}
        heap = [(0, node1)]
        while heap:
            d, u = heapq.heappop(heap)
            if u == node2:
                return d
            if d > dist.get(u, inf):
                continue
            for v, w in self.g[u]:
                nd = d + w
                if nd < dist.get(v, inf):
                    dist[v] = nd
                    heapq.heappush(heap, (nd, v))
        return -1


if __name__ == "__main__":
    g = Graph(4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]])
    assert g.shortestPath(3, 2) == 6
    assert g.shortestPath(0, 3) == -1
    g.addEdge([1, 3, 4])
    assert g.shortestPath(0, 3) == 6
    print("lc2642 ok")
