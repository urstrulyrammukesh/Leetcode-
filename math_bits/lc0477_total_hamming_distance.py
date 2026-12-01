"""LeetCode 477. Total Hamming Distance (Medium)
Approach: Per bit position, ones * zeros pairs differ there; add that up over 32 bits
Time O(32 n), space O(1).
"""


class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:
        n, total = len(nums), 0
        for bit in range(32):
            ones = sum((x >> bit) & 1 for x in nums)
            total += ones * (n - ones)
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.totalHammingDistance([4, 14, 2]) == 6
    assert s.totalHammingDistance([4, 14, 4]) == 4
    print("lc477 ok")
