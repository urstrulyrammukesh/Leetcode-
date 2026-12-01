"""LeetCode 371. Sum of Two Integers (Medium)
Approach: Without + or -: a ^ b adds without carries and (a & b) << 1 is the carry; repeat until
there is no carry. Python ints are unbounded, so mask to 32 bits and fix the sign at the end.
Time O(32), space O(1).
"""


class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK, MAX = 0xFFFFFFFF, 0x7FFFFFFF
        a &= MASK
        b &= MASK
        while b:
            a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
        return a if a <= MAX else ~(a ^ MASK)


if __name__ == "__main__":
    s = Solution()
    assert s.getSum(1, 2) == 3
    assert s.getSum(2, 3) == 5
    assert s.getSum(-1, 1) == 0
    assert s.getSum(-5, -7) == -12
    assert s.getSum(-1000, 999) == -1
    print("lc371 ok")
