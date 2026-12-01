"""LeetCode 1664. Ways to Make a Fair Array (Medium)
Approach: Prefix sums of even and odd positions; removing index i swaps the parity of everything to its right
Time O(n), space O(1).
"""


class Solution:
    def waysToMakeFair(self, nums: list[int]) -> int:
        total_even, total_odd = sum(nums[0::2]), sum(nums[1::2])
        left_even = left_odd = count = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                right_even, right_odd = total_even - left_even - x, total_odd - left_odd
            else:
                right_even, right_odd = total_even - left_even, total_odd - left_odd - x
            if left_even + right_odd == left_odd + right_even:
                count += 1
            if i % 2 == 0:
                left_even += x
            else:
                left_odd += x
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.waysToMakeFair([2, 1, 6, 4]) == 1
    assert s.waysToMakeFair([1, 1, 1]) == 3
    assert s.waysToMakeFair([1, 2, 3]) == 0
    print("lc1664 ok")
