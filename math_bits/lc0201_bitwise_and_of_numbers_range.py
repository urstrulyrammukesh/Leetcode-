"""LeetCode 201. Bitwise AND of Numbers Range (Medium)
Approach: The AND of a range keeps only the common binary prefix of left and right; every bit
after it flips somewhere in the range. Shift both right until they are equal, then shift back.
Time O(log n), space O(1).
"""


class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift


if __name__ == "__main__":
    s = Solution()
    assert s.rangeBitwiseAnd(5, 7) == 4
    assert s.rangeBitwiseAnd(0, 0) == 0
    assert s.rangeBitwiseAnd(1, 2147483647) == 0
    assert s.rangeBitwiseAnd(12, 15) == 12
    print("lc201 ok")
