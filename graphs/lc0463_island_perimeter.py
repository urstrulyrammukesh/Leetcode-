"""LeetCode 463. Island Perimeter (Easy)
Approach: Each land cell adds 4 edges; every pair of touching land cells hides 2 of them. Count
land cells and their right/down land neighbours.
Time O(m * n), space O(1).
"""


class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        cells = shared = 0
        for r, row in enumerate(grid):
            for c, v in enumerate(row):
                if v:
                    cells += 1
                    if r + 1 < len(grid) and grid[r + 1][c]:
                        shared += 1
                    if c + 1 < len(row) and row[c + 1]:
                        shared += 1
        return 4 * cells - 2 * shared


if __name__ == "__main__":
    s = Solution()
    assert s.islandPerimeter([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]) == 16
    assert s.islandPerimeter([[1]]) == 4
    assert s.islandPerimeter([[1, 0]]) == 4
    assert s.islandPerimeter([[1, 1], [1, 1]]) == 8
    print("lc463 ok")
