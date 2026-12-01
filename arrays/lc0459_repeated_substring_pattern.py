"""LeetCode 459. Repeated Substring Pattern (Easy)
Approach: s is a repeated block exactly when s appears inside (s + s) with the first and last letters removed
Time O(n), space O(n).
"""


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return s in (s + s)[1:-1]


if __name__ == "__main__":
    s = Solution()
    assert s.repeatedSubstringPattern("abab")
    assert not s.repeatedSubstringPattern("aba")
    assert s.repeatedSubstringPattern("abcabcabcabc")
    print("lc459 ok")
