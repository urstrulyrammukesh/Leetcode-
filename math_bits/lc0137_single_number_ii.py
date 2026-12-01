"""LeetCode 137. Single Number II (Medium)
Approach: Count each bit position over all numbers. Numbers that appear three times add a
multiple of 3 to every count, so count % 3 is the single number's bit. Fix the sign for 32 bits.
Time O(32 n), space O(1).
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for bit in range(32):
            count = sum((x >> bit) & 1 for x in nums)
            if count % 3:
                result |= 1 << bit
        if result >= 2**31:  # bit 31 set: it is a negative number
            result -= 2**32
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.singleNumber([2, 2, 3, 2]) == 3
    assert s.singleNumber([0, 1, 0, 1, 0, 1, 99]) == 99
    assert s.singleNumber([-2, -2, 1, 1, 4, 1, 4, 4, -4, -2]) == -4
    assert s.singleNumber([7]) == 7
    print("lc137 ok")
