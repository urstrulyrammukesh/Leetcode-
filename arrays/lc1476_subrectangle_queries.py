"""LeetCode 1476. Subrectangle Queries (Medium)
Approach: Record updates instead of applying them; a read checks updates newest-first and falls back to the original grid
Time O(1) update, O(u) read; space O(u).
"""


class SubrectangleQueries:
    def __init__(self, rectangle: list[list[int]]):
        self.rect = rectangle
        self.updates = []

    def updateSubrectangle(self, row1: int, col1: int, row2: int, col2: int, newValue: int) -> None:
        self.updates.append((row1, col1, row2, col2, newValue))

    def getValue(self, row: int, col: int) -> int:
        for r1, c1, r2, c2, v in reversed(self.updates):
            if r1 <= row <= r2 and c1 <= col <= c2:
                return v
        return self.rect[row][col]


if __name__ == "__main__":
    q = SubrectangleQueries([[1, 2, 1], [4, 3, 4], [3, 2, 1], [1, 1, 1]])
    assert q.getValue(0, 2) == 1
    q.updateSubrectangle(0, 0, 3, 2, 5); assert q.getValue(0, 2) == 5
    q.updateSubrectangle(3, 0, 3, 2, 10); assert q.getValue(3, 1) == 10 and q.getValue(0, 2) == 5
    print("lc1476 ok")
