"""LeetCode 500. Keyboard Row (Easy)
Approach: Keep a word if its set of letters is a subset of one keyboard row's letters
Time O(total letters), space O(1).
"""


class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        rows = [set("qwertyuiop"), set("asdfghjkl"), set("zxcvbnm")]
        return [w for w in words if any(set(w.lower()) <= row for row in rows)]


if __name__ == "__main__":
    s = Solution()
    assert s.findWords(["Hello", "Alaska", "Dad", "Peace"]) == ["Alaska", "Dad"]
    assert s.findWords(["omk"]) == []
    print("lc500 ok")
