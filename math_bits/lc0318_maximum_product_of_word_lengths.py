"""LeetCode 318. Maximum Product of Word Lengths (Medium)
Approach: Turn each word into a 26-bit mask of its letters; two words share no letter when their
masks AND to 0. Keep only the longest word per mask, then check every pair of masks.
Time O(n * L + k^2) for k distinct masks, space O(k).
"""


class Solution:
    def maxProduct(self, words: list[str]) -> int:
        longest = {}
        for w in words:
            mask = 0
            for ch in w:
                mask |= 1 << (ord(ch) - 97)
            longest[mask] = max(longest.get(mask, 0), len(w))
        items = list(longest.items())
        best = 0
        for i, (m1, l1) in enumerate(items):
            for m2, l2 in items[i + 1 :]:
                if m1 & m2 == 0:
                    best = max(best, l1 * l2)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxProduct(["abcw", "baz", "foo", "bar", "xtfn", "abcdef"]) == 16
    assert s.maxProduct(["a", "ab", "abc", "d", "cd", "bcd", "abcd"]) == 4
    assert s.maxProduct(["a", "aa", "aaa", "aaaa"]) == 0
    print("lc318 ok")
