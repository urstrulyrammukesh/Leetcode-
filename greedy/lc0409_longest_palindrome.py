"""LeetCode 409. Longest Palindrome (Easy)
Approach: Every letter can be used an even number of times (count // 2 * 2); if any letter has an
odd count, one more letter can sit in the middle.
Time O(n), space O(1) (52 letters).
"""
from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        length = 0
        odd = False
        for count in Counter(s).values():
            length += count // 2 * 2
            if count % 2:
                odd = True
        return length + (1 if odd else 0)


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindrome("abccccdd") == 7
    assert s.longestPalindrome("a") == 1
    assert s.longestPalindrome("Aa") == 1
    assert s.longestPalindrome("bb") == 2
    print("lc409 ok")
