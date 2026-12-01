"""LeetCode 399. Evaluate Division (Medium)
Approach: Each equation a / b = v is a weighted edge a -> b (v) and b -> a (1 / v). A query x / y
is the product of the weights along any path from x to y (BFS); unknown variables give -1.
Time O(Q * (V + E)), space O(V + E).
"""
from collections import defaultdict, deque


class Solution:
    def calcEquation(self, equations: list[list[str]], values: list[float], queries: list[list[str]]) -> list[float]:
        graph = defaultdict(dict)
        for (a, b), v in zip(equations, values):
            graph[a][b] = v
            graph[b][a] = 1 / v

        def solve(x: str, y: str) -> float:
            if x not in graph or y not in graph:
                return -1.0
            seen, queue = {x}, deque([(x, 1.0)])
            while queue:
                node, product = queue.popleft()
                if node == y:
                    return product
                for nxt, w in graph[node].items():
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, product * w))
            return -1.0

        return [solve(x, y) for x, y in queries]


if __name__ == "__main__":
    s = Solution()
    out = s.calcEquation([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])
    want = [6.0, 0.5, -1.0, 1.0, -1.0]
    assert all(abs(o - w) < 1e-9 for o, w in zip(out, want))
    out = s.calcEquation([["a", "b"], ["c", "d"]], [1.0, 1.0], [["a", "c"], ["b", "a"]])
    assert out == [-1.0, 1.0]
    print("lc399 ok")
