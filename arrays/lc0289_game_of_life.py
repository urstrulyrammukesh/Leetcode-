"""LeetCode 289. Game of Life (Medium)
Approach: In place with two bits per cell: bit 0 is the current state, bit 1 the next state.
Count live neighbours using bit 0 only, set bit 1, then shift every cell right by one.
Time O(m * n), space O(1).
"""


class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                live = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if (dr or dc) and 0 <= r + dr < rows and 0 <= c + dc < cols:
                            live += board[r + dr][c + dc] & 1
                if live == 3 or (live == 2 and board[r][c] & 1):
                    board[r][c] |= 2
        for r in range(rows):
            for c in range(cols):
                board[r][c] >>= 1


if __name__ == "__main__":
    s = Solution()
    board = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    s.gameOfLife(board)
    assert board == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
    board = [[1, 1], [1, 0]]
    s.gameOfLife(board)
    assert board == [[1, 1], [1, 1]]
    board = [[1]]
    s.gameOfLife(board)
    assert board == [[0]]
    print("lc289 ok")
