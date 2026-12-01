"""LeetCode 165. Compare Version Numbers (Medium)
Approach: Split both versions on dots and compare the parts as integers (so "01" == "1"); a
missing part counts as 0.
Time O(n + m), space O(n + m).
"""
from itertools import zip_longest


class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        for a, b in zip_longest(version1.split("."), version2.split("."), fillvalue="0"):
            x, y = int(a), int(b)
            if x != y:
                return 1 if x > y else -1
        return 0


if __name__ == "__main__":
    s = Solution()
    assert s.compareVersion("1.2", "1.10") == -1
    assert s.compareVersion("1.01", "1.001") == 0
    assert s.compareVersion("1.0", "1.0.0.0") == 0
    assert s.compareVersion("7.5.2.4", "7.5.3") == -1
    assert s.compareVersion("1.0.1", "1") == 1
    print("lc165 ok")
