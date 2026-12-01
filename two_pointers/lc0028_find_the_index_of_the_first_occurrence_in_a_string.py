"""LeetCode 28. Find the Index of the First Occurrence in a String (Easy)
Approach: KMP. Build the longest-proper-prefix-that-is-also-suffix table for the needle, then
scan the haystack once without ever moving backwards in it.
Time O(n + m), space O(m).
"""


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle:
            return 0
        lps = [0] * len(needle)
        k = 0
        for i in range(1, len(needle)):
            while k and needle[i] != needle[k]:
                k = lps[k - 1]
            if needle[i] == needle[k]:
                k += 1
            lps[i] = k
        j = 0
        for i, ch in enumerate(haystack):
            while j and ch != needle[j]:
                j = lps[j - 1]
            if ch == needle[j]:
                j += 1
                if j == len(needle):
                    return i - j + 1
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.strStr("sadbutsad", "sad") == 0
    assert s.strStr("leetcode", "leeto") == -1
    assert s.strStr("aaaaab", "aab") == 3
    assert s.strStr("mississippi", "issip") == 4
    assert s.strStr("a", "a") == 0
    print("lc28 ok")
