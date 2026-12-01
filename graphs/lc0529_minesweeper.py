"""LeetCode 529. Minesweeper (Medium)
Approach: Clicking a mine ends the game; otherwise BFS: a cell with mines around shows the count, an empty one opens its neighbours
Time O(mn), space O(mn).
"""
from collections import deque


class Solution:
    def updateBoard(self, board: list[list[str]], click: list[int]) -> list[list[str]]:
        r, c = click
        if board[r][c] == "M":
            board[r][c] = "X"
            return board
        m, n = len(board), len(board[0])
        queue = deque([(r, c)])
        while queue:
            r, c = queue.popleft()
            if board[r][c] != "E":
                continue
            around = [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                      if (dr or dc) and 0 <= r + dr < m and 0 <= c + dc < n]
            mines = sum(board[a][b] == "M" for a, b in around)
            if mines:
                board[r][c] = str(mines)
            else:
                board[r][c] = "B"
                queue.extend((a, b) for a, b in around if board[a][b] == "E")
        return board


if __name__ == "__main__":
    s = Solution()
    board = [["E", "E", "E", "E", "E"], ["E", "E", "M", "E", "E"], ["E", "E", "E", "E", "E"], ["E", "E", "E", "E", "E"]]
    after = [["B", "1", "E", "1", "B"], ["B", "1", "M", "1", "B"], ["B", "1", "1", "1", "B"], ["B", "B", "B", "B", "B"]]
    assert s.updateBoard(board, [3, 0]) == after
    boom = [["B", "1", "E", "1", "B"], ["B", "1", "X", "1", "B"], ["B", "1", "1", "1", "B"], ["B", "B", "B", "B", "B"]]
    assert s.updateBoard([row[:] for row in after], [1, 2]) == boom
    print("lc529 ok")
