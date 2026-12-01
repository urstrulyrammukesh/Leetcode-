"""LeetCode 387. First Unique Character in a String (Easy)
Approach: Count every letter, then return the first index whose letter has count 1.
Time O(n), space O(1) (26 letters).
"""
from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = Counter(s)
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.firstUniqChar("leetcode") == 0
    assert s.firstUniqChar("loveleetcode") == 2
    assert s.firstUniqChar("aabb") == -1
    print("lc387 ok")
