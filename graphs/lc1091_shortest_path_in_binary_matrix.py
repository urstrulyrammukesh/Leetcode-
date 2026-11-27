"""LeetCode 1091. Shortest Path in Binary Matrix (Medium)
Approach: BFS from the top-left over 0-cells in all 8 directions; the first time we reach the
bottom-right, the path length is the answer. Mark cells as visited when they are queued.
Hinglish: BFS hamesha sabse chhota raasta pehle deta hai jab har step ki cost same ho.
Time O(n^2), space O(n^2).
"""
from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)
        if grid[0][0] or grid[n - 1][n - 1]:
            return -1
        seen = [[False] * n for _ in range(n)]
        seen[0][0] = True
        queue = deque([(0, 0, 1)])
        while queue:
            r, c, d = queue.popleft()
            if r == n - 1 and c == n - 1:
                return d
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and not grid[nr][nc] and not seen[nr][nc]:
                        seen[nr][nc] = True
                        queue.append((nr, nc, d + 1))
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.shortestPathBinaryMatrix([[0, 1], [1, 0]]) == 2
    assert s.shortestPathBinaryMatrix([[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
    assert s.shortestPathBinaryMatrix([[1, 0, 0], [1, 1, 0], [1, 1, 0]]) == -1
    assert s.shortestPathBinaryMatrix([[0]]) == 1
    assert s.shortestPathBinaryMatrix([[0, 1, 1], [1, 1, 1], [1, 1, 0]]) == -1
    print("lc1091 ok")
