"""LeetCode 214. Shortest Palindrome (Hard)
Approach: KMP failure function of s + '#' + reverse(s) gives the longest palindromic prefix; put the reversed rest in front
Time O(n), space O(n).
"""


class Solution:
    def shortestPalindrome(self, s: str) -> str:
        t = s + "#" + s[::-1]
        fail = [0] * len(t)
        for i in range(1, len(t)):
            j = fail[i - 1]
            while j and t[i] != t[j]:
                j = fail[j - 1]
            if t[i] == t[j]:
                j += 1
            fail[i] = j
        return s[fail[-1]:][::-1] + s


if __name__ == "__main__":
    s = Solution()
    assert s.shortestPalindrome("aacecaaa") == "aaacecaaa"
    assert s.shortestPalindrome("abcd") == "dcbabcd"
    assert s.shortestPalindrome("") == ""
    print("lc214 ok")
