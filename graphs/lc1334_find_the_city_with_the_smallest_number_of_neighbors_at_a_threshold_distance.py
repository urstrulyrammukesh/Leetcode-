"""LeetCode 1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance (Medium)
Approach: Floyd-Warshall for all-pairs distances, then pick the city with the fewest reachable cities (ties go to the larger index)
Time O(n^3), space O(n^2).
"""


class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        inf = float("inf")
        d = [[inf] * n for _ in range(n)]
        for i in range(n):
            d[i][i] = 0
        for a, b, w in edges:
            d[a][b] = d[b][a] = min(d[a][b], w)
        for k in range(n):
            dk = d[k]
            for i in range(n):
                dik = d[i][k]
                if dik == inf:
                    continue
                di = d[i]
                for j in range(n):
                    if dik + dk[j] < di[j]:
                        di[j] = dik + dk[j]
        best, ans = inf, -1
        for i in range(n):
            c = sum(1 for j in range(n) if d[i][j] <= distanceThreshold)
            if c <= best:
                best, ans = c, i
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findTheCity(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4) == 3
    assert s.findTheCity(5, [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], 2) == 0
    print("lc1334 ok")
