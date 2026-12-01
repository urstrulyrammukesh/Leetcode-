"""LeetCode 419. Battleships in a Board (Medium)
Approach: Count only the top-left cell of each ship: an X with no X above it and no X to its left
Time O(mn), space O(1).
"""


class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        count = 0
        for r, row in enumerate(board):
            for c, cell in enumerate(row):
                if cell == "X" and (r == 0 or board[r - 1][c] != "X") and (c == 0 or row[c - 1] != "X"):
                    count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countBattleships([["X", ".", ".", "X"], [".", ".", ".", "X"], [".", ".", ".", "X"]]) == 2
    assert s.countBattleships([["."]]) == 0
    print("lc419 ok")
