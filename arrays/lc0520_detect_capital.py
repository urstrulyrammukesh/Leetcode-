"""LeetCode 520. Detect Capital (Easy)
Approach: Valid when the word is all upper, all lower, or only the first letter is upper
Time O(n), space O(1).
"""


class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        return word.isupper() or word.islower() or word.istitle()


if __name__ == "__main__":
    s = Solution()
    assert s.detectCapitalUse("USA")
    assert not s.detectCapitalUse("FlaG")
    assert s.detectCapitalUse("Google")
    assert s.detectCapitalUse("leetcode")
    print("lc520 ok")
