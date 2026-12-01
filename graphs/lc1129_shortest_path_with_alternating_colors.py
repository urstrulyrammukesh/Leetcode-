"""LeetCode 1129. Shortest Path with Alternating Colors (Medium)
Approach: BFS over (node, colour of the next edge); the first time a node is reached is its distance
Time O(n + e), space O(n + e).
"""
from collections import defaultdict, deque


class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: list[list[int]], blueEdges: list[list[int]]) -> list[int]:
        g = [defaultdict(list), defaultdict(list)]
        for a, b in redEdges:
            g[0][a].append(b)
        for a, b in blueEdges:
            g[1][a].append(b)
        res = [-1] * n
        q = deque([(0, 0, 0), (0, 1, 0)])
        seen = {(0, 0), (0, 1)}
        while q:
            u, c, d = q.popleft()
            if res[u] == -1:
                res[u] = d
            for v in g[c][u]:
                if (v, 1 - c) not in seen:
                    seen.add((v, 1 - c))
                    q.append((v, 1 - c, d + 1))
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.shortestAlternatingPaths(3, [[0, 1], [1, 2]], []) == [0, 1, -1]
    assert s.shortestAlternatingPaths(3, [[0, 1]], [[2, 1]]) == [0, 1, -1]
    print("lc1129 ok")
