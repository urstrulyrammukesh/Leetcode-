"""LeetCode 526. Beautiful Arrangement (Medium)
Approach: Fill positions 1..n in order with a bitmask of used numbers, memoised on the mask
Time O(n * 2^n), space O(2^n).
"""
from functools import lru_cache


class Solution:
    def countArrangement(self, n: int) -> int:
        @lru_cache(maxsize=None)
        def count(pos: int, used: int) -> int:
            if pos > n:
                return 1
            total = 0
            for v in range(1, n + 1):
                if not used >> v & 1 and (v % pos == 0 or pos % v == 0):
                    total += count(pos + 1, used | 1 << v)
            return total

        return count(1, 0)


if __name__ == "__main__":
    s = Solution()
    assert s.countArrangement(2) == 2
    assert s.countArrangement(1) == 1
    assert s.countArrangement(3) == 3
    print("lc526 ok")
