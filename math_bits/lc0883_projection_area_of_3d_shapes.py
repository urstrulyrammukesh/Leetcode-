"""LeetCode 883. Projection Area of 3D Shapes (Easy)
Approach: Top view = non-zero cells, front view = sum of row maxima, side view = sum of column maxima
Time O(n^2), space O(n).
"""


class Solution:
    def projectionArea(self, grid: list[list[int]]) -> int:
        top = sum(v > 0 for row in grid for v in row)
        front = sum(max(row) for row in grid)
        side = sum(max(col) for col in zip(*grid))
        return top + front + side


if __name__ == "__main__":
    s = Solution()
    assert s.projectionArea([[1, 2], [3, 4]]) == 17 and s.projectionArea([[2]]) == 5 and s.projectionArea([[1, 0], [0, 2]]) == 8
    print("lc883 ok")
