"""LeetCode 383. Ransom Note (Easy)
Approach: Count the magazine letters; every letter of the note must still have a count left.
Time O(m + n), space O(1) (26 letters).
"""
from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        have = Counter(magazine)
        for ch in ransomNote:
            if have[ch] == 0:
                return False
            have[ch] -= 1
        return True


if __name__ == "__main__":
    s = Solution()
    assert not s.canConstruct("a", "b")
    assert not s.canConstruct("aa", "ab")
    assert s.canConstruct("aa", "aab")
    assert s.canConstruct("", "x")
    print("lc383 ok")
