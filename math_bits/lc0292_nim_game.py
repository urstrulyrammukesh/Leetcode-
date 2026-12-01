"""LeetCode 292. Nim Game (Easy)
Approach: You lose exactly when n is a multiple of 4: whatever you take, the friend tops the round up to 4
Time O(1), space O(1).
"""


class Solution:
    def canWinNim(self, n: int) -> bool:
        return n % 4 != 0


if __name__ == "__main__":
    s = Solution()
    assert not s.canWinNim(4)
    assert s.canWinNim(1)
    assert s.canWinNim(7)
    print("lc292 ok")
