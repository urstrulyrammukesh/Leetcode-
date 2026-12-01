"""LeetCode 2223. Sum of Scores of Built Strings (Hard)
Approach: Z-function: z[i] is the common prefix of s and s[i:], which is exactly each score; add them up
Time O(n), space O(n).
"""


class Solution:
    def sumScores(self, s: str) -> int:
        n = len(s)
        z = [0] * n
        z[0] = n
        l = r = 0
        for i in range(1, n):
            if i < r:
                z[i] = min(r - i, z[i - l])
            while i + z[i] < n and s[z[i]] == s[i + z[i]]:
                z[i] += 1
            if i + z[i] > r:
                l, r = i, i + z[i]
        return sum(z)


if __name__ == "__main__":
    s = Solution()
    assert s.sumScores("babab") == 9
    assert s.sumScores("azbazbzaz") == 14
    print("lc2223 ok")
