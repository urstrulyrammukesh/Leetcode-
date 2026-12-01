"""LeetCode 1557. Minimum Number of Vertices to Reach All Nodes (Medium)
Approach: In a DAG the answer is exactly the nodes with no incoming edge
Time O(n + e), space O(n).
"""


class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        has_in = {b for _, b in edges}
        return [v for v in range(n) if v not in has_in]


if __name__ == "__main__":
    s = Solution()
    assert s.findSmallestSetOfVertices(6, [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]) == [0, 3]
    assert s.findSmallestSetOfVertices(5, [[0, 1], [2, 1], [3, 1], [1, 4], [2, 4]]) == [0, 2, 3]
    print("lc1557 ok")
