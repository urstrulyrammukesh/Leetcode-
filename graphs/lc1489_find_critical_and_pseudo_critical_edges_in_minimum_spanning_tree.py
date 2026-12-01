"""LeetCode 1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree (Hard)
Approach: Kruskal's MST weight as a baseline; an edge is critical if skipping it raises the weight, pseudo-critical if forcing it keeps the weight
Time O(e^2 * alpha(n)), space O(n + e).
"""


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        edges = sorted((e + [i] for i, e in enumerate(edges)), key=lambda e: e[2])

        def mst(skip=-1, force=-1):
            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            total = used = 0
            if force != -1:
                a, b, w, _ = edges[force]
                parent[find(a)] = find(b)
                total += w
                used += 1
            for k, (a, b, w, _) in enumerate(edges):
                if k == skip:
                    continue
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
                    total += w
                    used += 1
            return total if used == n - 1 else float("inf")

        base = mst()
        critical, pseudo = [], []
        for k in range(len(edges)):
            if mst(skip=k) > base:
                critical.append(edges[k][3])
            elif mst(force=k) == base:
                pseudo.append(edges[k][3])
        return [critical, pseudo]


if __name__ == "__main__":
    s = Solution()
    edges = [[0, 1, 1], [1, 2, 1], [2, 3, 2], [0, 3, 2], [0, 4, 3], [3, 4, 3], [1, 4, 6]]
    crit, pseudo = s.findCriticalAndPseudoCriticalEdges(5, edges)
    assert sorted(crit) == [0, 1] and sorted(pseudo) == [2, 3, 4, 5]
    crit, pseudo = s.findCriticalAndPseudoCriticalEdges(4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 1]])
    assert crit == [] and sorted(pseudo) == [0, 1, 2, 3]
    print("lc1489 ok")
