"""LeetCode 260. Single Number III (Medium)
Approach: XOR of all gives a ^ b; its lowest set bit splits the numbers into two groups with one answer each
Time O(n), space O(1).
"""


class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor = 0
        for x in nums:
            xor ^= x
        low = xor & -xor
        a = 0
        for x in nums:
            if x & low:
                a ^= x
        return [a, xor ^ a]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.singleNumber([1, 2, 1, 3, 2, 5])) == [3, 5]
    assert sorted(s.singleNumber([-1, 0])) == [-1, 0]
    print("lc260 ok")
