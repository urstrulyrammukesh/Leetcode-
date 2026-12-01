"""LeetCode 498. Diagonal Traverse (Medium)
Approach: Collect each anti-diagonal r + c = d top to bottom, and reverse it on even d so the walk zigzags
Time O(mn), space O(1) besides the output.
"""


class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        m, n = len(mat), len(mat[0])
        out = []
        for d in range(m + n - 1):
            cells = [mat[r][d - r] for r in range(max(0, d - n + 1), min(m, d + 1))]
            out.extend(cells[::-1] if d % 2 == 0 else cells)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.findDiagonalOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 4, 7, 5, 3, 6, 8, 9]
    assert s.findDiagonalOrder([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    print("lc498 ok")
