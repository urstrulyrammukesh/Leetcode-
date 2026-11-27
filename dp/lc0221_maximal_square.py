"""LeetCode 221. Maximal Square (Medium)
Approach: dp[r][c] = side of the biggest all-'1' square whose bottom-right corner is (r, c)
= 1 + min(top, left, top-left). Keep one row of dp.
Hinglish: ek square tabhi bada hota hai jab upar, left aur diagonal teeno taraf bhi square ho; sabse chhote wale + 1.
Time O(rows * cols), space O(cols).
"""


class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        cols = len(matrix[0])
        dp, best = [0] * (cols + 1), 0
        for row in matrix:
            prev_diag = 0
            for c in range(1, cols + 1):
                above = dp[c]
                dp[c] = 1 + min(dp[c], dp[c - 1], prev_diag) if row[c - 1] == "1" else 0
                best = max(best, dp[c])
                prev_diag = above
        return best * best


if __name__ == "__main__":
    s = Solution()
    assert s.maximalSquare([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"],
                            ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]]) == 4
    assert s.maximalSquare([["0", "1"], ["1", "0"]]) == 1
    assert s.maximalSquare([["0"]]) == 0
    assert s.maximalSquare([["1", "1", "1"], ["1", "1", "1"], ["1", "1", "1"]]) == 9
    print("lc221 ok")
