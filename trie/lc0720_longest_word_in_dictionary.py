"""LeetCode 720. Longest Word in Dictionary (Medium)
Approach: Go through words in sorted order; keep the longest word whose every prefix is also a word
Time O(sum of len^2), space O(total length).
"""


class Solution:
    def longestWord(self, words: list[str]) -> str:
        word_set = set(words)
        best = ""
        for w in sorted(words):
            if len(w) > len(best) and all(w[:k] in word_set for k in range(1, len(w))):
                best = w
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestWord(["w", "wo", "wor", "worl", "world"]) == "world"
    assert s.longestWord(["a", "banana", "app", "appl", "ap", "apply", "apple"]) == "apple"
    print("lc720 ok")
