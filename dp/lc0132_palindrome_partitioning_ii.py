"""LeetCode 132. Palindrome Partitioning II (Hard)
Approach: Expand every palindrome around each center; a palindrome s[l..r] gives cuts[r+1] = cuts[l] + 1
Time O(n^2), space O(n).
"""


class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cuts = list(range(-1, n))  # cuts[i] = fewest cuts for s[:i]
        for center in range(n):
            for l, r in ((center, center), (center, center + 1)):
                while l >= 0 and r < n and s[l] == s[r]:
                    cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1)
                    l -= 1
                    r += 1
        return cuts[n]


if __name__ == "__main__":
    s = Solution()
    assert s.minCut("aab") == 1
    assert s.minCut("a") == 0
    assert s.minCut("ab") == 1
    assert s.minCut("abccbc") == 2
    print("lc132 ok")
