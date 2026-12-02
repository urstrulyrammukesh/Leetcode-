"""LeetCode 30. Substring with Concatenation of All Words (Hard)
Approach: For each of the L offsets, slide a window word by word, counting words and shrinking when a word appears too often
Time O(n * L), space O(m) for m words of length L.
"""
from collections import Counter


class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if not s or not words:
            return []
        L, k = len(words[0]), len(words)
        need = Counter(words)
        out = []
        for off in range(L):
            left, count, seen = off, 0, Counter()
            for right in range(off, len(s) - L + 1, L):
                w = s[right:right + L]
                if w in need:
                    seen[w] += 1
                    count += 1
                    while seen[w] > need[w]:
                        seen[s[left:left + L]] -= 1
                        left += L
                        count -= 1
                    if count == k:
                        out.append(left)
                        seen[s[left:left + L]] -= 1
                        left += L
                        count -= 1
                else:
                    seen.clear()
                    count = 0
                    left = right + L
        return sorted(out)


if __name__ == "__main__":
    s = Solution()
    assert s.findSubstring("barfoothefoobarman", ["foo", "bar"]) == [0, 9]
    assert s.findSubstring("wordgoodgoodgoodbestword", ["word", "good", "best", "word"]) == []
    assert s.findSubstring("barfoofoobarthefoobarman", ["bar", "foo", "the"]) == [6, 9, 12]
    assert s.findSubstring("aaaaaa", ["aa", "aa"]) == [0, 1, 2]
    print("lc30 ok")
