"""LeetCode 467. Unique Substrings in Wraparound String (Medium)
Approach: For each ending letter keep the longest run of consecutive letters ending there; the answer is the sum
Time O(n), space O(1).
"""


class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        longest = {}
        run = 0
        for i, ch in enumerate(s):
            if i and (ord(ch) - ord(s[i - 1])) % 26 == 1:
                run += 1
            else:
                run = 1
            longest[ch] = max(longest.get(ch, 0), run)
        return sum(longest.values())


if __name__ == "__main__":
    s = Solution()
    assert s.findSubstringInWraproundString("a") == 1
    assert s.findSubstringInWraproundString("cac") == 2
    assert s.findSubstringInWraproundString("zab") == 6
    print("lc467 ok")
