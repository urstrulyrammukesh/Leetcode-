"""LeetCode 336. Palindrome Pairs (Hard)
Approach: Map each reversed word to its index; split every word into prefix + suffix and look up the reverse of the non-palindromic part
Time O(n * k^2), space O(n * k).
"""


class Solution:
    def palindromePairs(self, words: list[str]) -> list[list[int]]:
        idx = {w[::-1]: i for i, w in enumerate(words)}
        out = []
        for i, w in enumerate(words):
            for k in range(len(w) + 1):
                pre, suf = w[:k], w[k:]
                if k > 0 and pre == pre[::-1]:
                    j = idx.get(suf)
                    if j is not None and j != i:
                        out.append([j, i])
                if suf == suf[::-1]:
                    j = idx.get(pre)
                    if j is not None and j != i:
                        out.append([i, j])
        return out


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.palindromePairs(["abcd", "dcba", "lls", "s", "sssll"])) == [[0, 1], [1, 0], [2, 4], [3, 2]]
    assert sorted(s.palindromePairs(["bat", "tab", "cat"])) == [[0, 1], [1, 0]]
    assert sorted(s.palindromePairs(["a", ""])) == [[0, 1], [1, 0]]
    print("lc336 ok")
