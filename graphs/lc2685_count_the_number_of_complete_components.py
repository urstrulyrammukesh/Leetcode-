"""LeetCode 2685. Count the Number of Complete Components (Medium)
Approach: Union-find, then a component with k nodes is complete when it has k*(k-1)/2 edges
Time O(n + e), space O(n).
"""
from collections import Counter


class Solution:
    def countCompleteComponents(self, n: int, edges: list[list[int]]) -> int:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in edges:
            parent[find(a)] = find(b)
        nodes = Counter(find(v) for v in range(n))
        edge_count = Counter(find(a) for a, _ in edges)
        return sum(1 for r, k in nodes.items() if edge_count[r] == k * (k - 1) // 2)


if __name__ == "__main__":
    s = Solution()
    assert s.countCompleteComponents(6, [[0, 1], [0, 2], [1, 2], [3, 4]]) == 3
    assert s.countCompleteComponents(6, [[0, 1], [0, 2], [1, 2], [3, 4], [3, 5]]) == 1
    print("lc2685 ok")
