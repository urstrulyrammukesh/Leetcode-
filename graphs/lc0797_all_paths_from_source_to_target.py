"""LeetCode 797. All Paths From Source to Target (Medium)
Approach: DFS over the DAG with a path list, recording the path whenever it reaches the last node
Time O(2^n * n), space O(n).
"""


class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        target, out = len(graph) - 1, []

        def dfs(u, path):
            if u == target:
                out.append(path[:])
                return
            for v in graph[u]:
                path.append(v)
                dfs(v, path)
                path.pop()

        dfs(0, [0])
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.allPathsSourceTarget([[1, 2], [3], [3], []]) == [[0, 1, 3], [0, 2, 3]]
    assert sorted(s.allPathsSourceTarget([[4, 3, 1], [3, 2, 4], [3], [4], []])) == sorted([[0, 4], [0, 3, 4], [0, 1, 3, 4], [0, 1, 2, 3, 4], [0, 1, 4]])
    print("lc797 ok")
