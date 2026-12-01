"""LeetCode 451. Sort Characters By Frequency (Medium)
Approach: Count the characters, then write each character count times, most frequent first.
Time O(n + k log k) for k distinct characters, space O(n).
"""
from collections import Counter


class Solution:
    def frequencySort(self, s: str) -> str:
        return "".join(ch * count for ch, count in Counter(s).most_common())


if __name__ == "__main__":
    s = Solution()
    assert s.frequencySort("tree") in ("eert", "eetr")
    assert s.frequencySort("cccaaa") in ("cccaaa", "aaaccc")
    assert s.frequencySort("Aabb") in ("bbAa", "bbaA")
    print("lc451 ok")
