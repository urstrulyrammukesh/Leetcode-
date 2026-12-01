"""LeetCode 524. Longest Word in Dictionary through Deleting (Medium)
Approach: Try words longest first (ties alphabetical); the first one that is a subsequence of s wins
Time O(d log d + d * n), space O(d).
"""


class Solution:
    def findLongestWord(self, s: str, dictionary: list[str]) -> str:
        def is_subsequence(word: str) -> bool:
            it = iter(s)
            return all(ch in it for ch in word)

        for word in sorted(dictionary, key=lambda w: (-len(w), w)):
            if is_subsequence(word):
                return word
        return ""


if __name__ == "__main__":
    s = Solution()
    assert s.findLongestWord("abpcplea", ["ale", "apple", "monkey", "plea"]) == "apple"
    assert s.findLongestWord("abpcplea", ["a", "b", "c"]) == "a"
    assert s.findLongestWord("abc", ["d"]) == ""
    print("lc524 ok")
