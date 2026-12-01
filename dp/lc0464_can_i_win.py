"""LeetCode 464. Can I Win (Medium)
Approach: Memoised game search over the bitmask of used numbers: a position wins if some move wins at once or leaves the opponent losing
Time O(2^m * m), space O(2^m).
"""
from functools import lru_cache


class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if desiredTotal <= 0:
            return True
        if maxChoosableInteger * (maxChoosableInteger + 1) // 2 < desiredTotal:
            return False

        @lru_cache(maxsize=None)
        def wins(used: int, remaining: int) -> bool:
            for i in range(1, maxChoosableInteger + 1):
                bit = 1 << i
                if used & bit:
                    continue
                if i >= remaining or not wins(used | bit, remaining - i):
                    return True
            return False

        return wins(0, desiredTotal)


if __name__ == "__main__":
    s = Solution()
    assert not s.canIWin(10, 11)
    assert s.canIWin(10, 0)
    assert s.canIWin(10, 1)
    print("lc464 ok")
