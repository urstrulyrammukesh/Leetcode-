"""LeetCode 2065. Maximum Path Quality of a Graph (Hard)
Approach: Time limits keep paths short, so DFS every walk from 0 within maxTime, counting each node's value once
Time O(4^(maxTime/minEdge)), space O(n).
"""
from collections import defaultdict


class Solution:
    def maximalPathQuality(self, values: list[int], edges: list[list[int]], maxTime: int) -> int:
        g = defaultdict(list)
        for a, b, t in edges:
            g[a].append((b, t))
            g[b].append((a, t))
        best = 0
        visits = [0] * len(values)
        visits[0] = 1

        def dfs(u, time, quality):
            nonlocal best
            if u == 0:
                best = max(best, quality)
            for v, t in g[u]:
                if time + t <= maxTime:
                    visits[v] += 1
                    dfs(v, time + t, quality + (values[v] if visits[v] == 1 else 0))
                    visits[v] -= 1

        dfs(0, 0, values[0])
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maximalPathQuality([0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49) == 75
    assert s.maximalPathQuality([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30) == 25
    print("lc2065 ok")
