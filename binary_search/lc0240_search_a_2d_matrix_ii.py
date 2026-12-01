"""LeetCode 240. Search a 2D Matrix II (Medium)
Approach: Start at the top-right corner. If the value is too big, move left (the whole column
below is bigger); if too small, move down (the whole row to the left is smaller).
Time O(m + n), space O(1).
"""


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        r, c = 0, len(matrix[0]) - 1
        while r < len(matrix) and c >= 0:
            value = matrix[r][c]
            if value == target:
                return True
            if value > target:
                c -= 1
            else:
                r += 1
        return False


if __name__ == "__main__":
    s = Solution()
    grid = [
        [1, 4, 7, 11, 15],
        [2, 5, 8, 12, 19],
        [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30],
    ]
    assert s.searchMatrix(grid, 5)
    assert not s.searchMatrix(grid, 20)
    assert all(s.searchMatrix(grid, v) for row in grid for v in row)
    assert not s.searchMatrix([[-5]], -2)
    print("lc240 ok")
