"""LeetCode 187. Repeated DNA Sequences (Medium)
Approach: Slide a window of length 10 over the string; a set of seen windows finds every window
that shows up a second time.
Time O(n), space O(n).
"""


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        seen, repeated = set(), set()
        for i in range(len(s) - 9):
            window = s[i : i + 10]
            if window in seen:
                repeated.add(window)
            seen.add(window)
        return list(repeated)


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT")) == ["AAAAACCCCC", "CCCCCAAAAA"]
    assert s.findRepeatedDnaSequences("AAAAAAAAAAAAA") == ["AAAAAAAAAA"]
    assert s.findRepeatedDnaSequences("ACGT") == []
    print("lc187 ok")
