"""LeetCode 59. Spiral Matrix II (Medium)
Approach: Same four boundaries as Spiral Matrix: fill the top row, right column, bottom row and
left column with 1, 2, 3, ... and shrink the boundaries after each side.
Time O(n^2), space O(1) besides the output.
"""


class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        grid = [[0] * n for _ in range(n)]
        top, bottom, left, right = 0, n - 1, 0, n - 1
        value = 1
        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                grid[top][c] = value
                value += 1
            top += 1
            for r in range(top, bottom + 1):
                grid[r][right] = value
                value += 1
            right -= 1
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    grid[bottom][c] = value
                    value += 1
                bottom -= 1
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    grid[r][left] = value
                    value += 1
                left += 1
        return grid


if __name__ == "__main__":
    s = Solution()
    assert s.generateMatrix(1) == [[1]]
    assert s.generateMatrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    assert s.generateMatrix(4) == [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]
    print("lc59 ok")
