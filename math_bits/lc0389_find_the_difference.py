"""LeetCode 389. Find the Difference (Easy)
Approach: XOR all characters of both strings: every letter that is in both cancels out, leaving
only the added one.
Time O(n), space O(1).
"""


class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        x = 0
        for ch in s + t:
            x ^= ord(ch)
        return chr(x)


if __name__ == "__main__":
    s = Solution()
    assert s.findTheDifference("abcd", "abcde") == "e"
    assert s.findTheDifference("", "y") == "y"
    assert s.findTheDifference("aab", "abaa") == "a"
    print("lc389 ok")
