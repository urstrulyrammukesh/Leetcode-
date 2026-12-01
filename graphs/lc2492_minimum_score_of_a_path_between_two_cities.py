"""LeetCode 2492. Minimum Score of a Path Between Two Cities (Medium)
Approach: A path may repeat roads, so the answer is the lightest road in city 1's connected component
Time O(n + e), space O(n).
"""


class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        parent = list(range(n + 1))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b, _ in roads:
            parent[find(a)] = find(b)
        root = find(1)
        return min(d for a, _, d in roads if find(a) == root)


if __name__ == "__main__":
    s = Solution()
    assert s.minScore(4, [[1, 2, 9], [2, 3, 6], [2, 4, 5], [1, 4, 7]]) == 5
    assert s.minScore(4, [[1, 2, 2], [1, 3, 4], [3, 4, 7]]) == 2
    print("lc2492 ok")
