"""LeetCode 2571. Minimum Operations to Reduce an Integer to 0 (Medium)
Approach: Greedy on bits: a lone 1 is removed with -1, a run of 1s (ending in 11) is cheaper to turn into one carry with +1
Time O(log n), space O(1).
"""


class Solution:
    def minOperations(self, n: int) -> int:
        ops = 0
        while n:
            if n & 1:
                n = n + 1 if n & 3 == 3 else n - 1
                ops += 1
            n >>= 1
        return ops


if __name__ == "__main__":
    s = Solution()
    assert s.minOperations(39) == 3 and s.minOperations(54) == 3 and s.minOperations(1) == 1
    print("lc2571 ok")
