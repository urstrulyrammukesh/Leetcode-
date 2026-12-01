"""LeetCode 174. Dungeon Game (Hard)
Approach: DP from the princess backwards: health needed at a cell = max(1, min(need right, need down) - cell value)
Time O(mn), space O(n).
"""


class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        m, n = len(dungeon), len(dungeon[0])
        need = [float("inf")] * (n + 1)
        need[n - 1] = 1
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):
                need[c] = max(1, min(need[c], need[c + 1]) - dungeon[r][c])
        return need[0]


if __name__ == "__main__":
    s = Solution()
    assert s.calculateMinimumHP([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]) == 7
    assert s.calculateMinimumHP([[0]]) == 1
    assert s.calculateMinimumHP([[100]]) == 1
    assert s.calculateMinimumHP([[-3]]) == 4
    print("lc174 ok")
