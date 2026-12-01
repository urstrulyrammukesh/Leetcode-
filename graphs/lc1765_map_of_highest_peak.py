"""LeetCode 1765. Map of Highest Peak (Medium)
Approach: Multi-source BFS from all water cells; each land cell's height is its distance to the nearest water
Time O(mn), space O(mn).
"""
from collections import deque


class Solution:
    def highestPeak(self, isWater: list[list[int]]) -> list[list[int]]:
        m, n = len(isWater), len(isWater[0])
        h = [[-1] * n for _ in range(m)]
        q = deque()
        for r in range(m):
            for c in range(n):
                if isWater[r][c]:
                    h[r][c] = 0
                    q.append((r, c))
        while q:
            r, c = q.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and h[nr][nc] == -1:
                    h[nr][nc] = h[r][c] + 1
                    q.append((nr, nc))
        return h


if __name__ == "__main__":
    s = Solution()
    assert s.highestPeak([[0, 1], [0, 0]]) == [[1, 0], [2, 1]]
    assert s.highestPeak([[0, 0, 1], [1, 0, 0], [0, 0, 0]]) == [[1, 1, 0], [0, 1, 1], [1, 2, 2]]
    print("lc1765 ok")
