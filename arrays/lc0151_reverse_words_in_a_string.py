"""LeetCode 151. Reverse Words in a String (Medium)
Approach: split() with no argument drops all the extra spaces; reverse the words and join them
with single spaces.
Time O(n), space O(n).
"""


class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join(reversed(s.split()))


if __name__ == "__main__":
    s = Solution()
    assert s.reverseWords("the sky is blue") == "blue is sky the"
    assert s.reverseWords("  hello world  ") == "world hello"
    assert s.reverseWords("a good   example") == "example good a"
    assert s.reverseWords("one") == "one"
    print("lc151 ok")
