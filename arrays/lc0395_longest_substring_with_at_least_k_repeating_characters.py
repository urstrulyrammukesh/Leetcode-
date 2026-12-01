"""LeetCode 395. Longest Substring with At Least K Repeating Characters (Medium)
Approach: Divide and conquer: a letter seen fewer than k times can't be in the answer, so split on it and solve each part
Time O(26 n), space O(n).
"""
from collections import Counter


class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0
        for ch, c in Counter(s).items():
            if c < k:
                return max(self.longestSubstring(part, k) for part in s.split(ch))
        return len(s)


if __name__ == "__main__":
    s = Solution()
    assert s.longestSubstring("aaabb", 3) == 3
    assert s.longestSubstring("ababbc", 2) == 5
    assert s.longestSubstring("a", 2) == 0
    print("lc395 ok")
