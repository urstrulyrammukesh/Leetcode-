"""LeetCode 472. Concatenated Words (Hard)
Approach: Word-break DP for each word against the word set, not allowing the word to match itself whole
Time O(sum of len^2), space O(total length).
"""


class Solution:
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:
        word_set = set(words)
        out = []
        for w in words:
            n = len(w)
            if not n:
                continue
            ok = [True] + [False] * n
            for i in range(1, n + 1):
                for j in range(i):
                    if ok[j] and i - j < n and w[j:i] in word_set:
                        ok[i] = True
                        break
            if ok[n]:
                out.append(w)
        return out


if __name__ == "__main__":
    s = Solution()
    words = ["cat", "cats", "catsdogcats", "dog", "dogcatsdog", "hippopotamuses", "rat", "ratcatdogcat"]
    assert sorted(s.findAllConcatenatedWordsInADict(words)) == ["catsdogcats", "dogcatsdog", "ratcatdogcat"]
    assert s.findAllConcatenatedWordsInADict(["cat", "dog", "catdog"]) == ["catdog"]
    print("lc472 ok")
