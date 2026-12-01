"""LeetCode 119. Pascal's Triangle II (Easy)
Approach: Keep one row and update it in place from right to left: row[j] += row[j - 1], then
append a 1. Going right to left means we never read a value we already changed.
Time O(k^2), space O(k).
"""


class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        row = [1]
        for _ in range(rowIndex):
            for j in range(len(row) - 1, 0, -1):
                row[j] += row[j - 1]
            row.append(1)
        return row


if __name__ == "__main__":
    s = Solution()
    assert s.getRow(0) == [1]
    assert s.getRow(1) == [1, 1]
    assert s.getRow(3) == [1, 3, 3, 1]
    assert s.getRow(5) == [1, 5, 10, 10, 5, 1]
    print("lc119 ok")
