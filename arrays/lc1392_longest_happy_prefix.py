"""LeetCode 1392. Longest Happy Prefix (Hard)
Approach: KMP failure function: its last value is the longest proper prefix that is also a suffix
Time O(n), space O(n).
"""


class Solution:
    def longestPrefix(self, s: str) -> str:
        fail = [0] * len(s)
        for i in range(1, len(s)):
            j = fail[i - 1]
            while j and s[i] != s[j]:
                j = fail[j - 1]
            if s[i] == s[j]:
                j += 1
            fail[i] = j
        return s[:fail[-1]]


if __name__ == "__main__":
    s = Solution()
    assert s.longestPrefix("level") == "l"
    assert s.longestPrefix("ababab") == "abab"
    assert s.longestPrefix("a") == ""
    print("lc1392 ok")
