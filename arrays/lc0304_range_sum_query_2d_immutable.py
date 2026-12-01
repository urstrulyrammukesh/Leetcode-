"""LeetCode 304. Range Sum Query 2D - Immutable (Medium)
Approach: 2D prefix sums; a rectangle is one prefix minus two prefixes plus the corner counted twice
Time O(mn) to build, O(1) per query; space O(mn).
"""


class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        m, n = len(matrix), len(matrix[0])
        self.pre = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            for c in range(n):
                self.pre[r + 1][c + 1] = matrix[r][c] + self.pre[r][c + 1] + self.pre[r + 1][c] - self.pre[r][c]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.pre
        return p[row2 + 1][col2 + 1] - p[row1][col2 + 1] - p[row2 + 1][col1] + p[row1][col1]


if __name__ == "__main__":
    nm = NumMatrix([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]])
    assert nm.sumRegion(2, 1, 4, 3) == 8
    assert nm.sumRegion(1, 1, 2, 2) == 11
    assert nm.sumRegion(1, 2, 2, 4) == 12
    print("lc304 ok")
