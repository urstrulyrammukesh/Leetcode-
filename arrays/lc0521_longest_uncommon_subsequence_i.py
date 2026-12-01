"""LeetCode 521. Longest Uncommon Subsequence I (Easy)
Approach: If the strings differ, the longer one (whole) is not a subsequence of the other; if equal, there is none
Time O(n), space O(1).
"""


class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        return -1 if a == b else max(len(a), len(b))


if __name__ == "__main__":
    s = Solution()
    assert s.findLUSlength("aba", "cdc") == 3
    assert s.findLUSlength("aaa", "bbb") == 3
    assert s.findLUSlength("aaa", "aaa") == -1
    print("lc521 ok")
