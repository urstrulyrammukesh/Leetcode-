"""LeetCode 421. Maximum XOR of Two Numbers in an Array (Medium)
Approach: Build the answer bit by bit from the top: keep the bit if two prefixes XOR to the candidate (checked with a set)
Time O(31 n), space O(n).
"""


class Solution:
    def findMaximumXOR(self, nums: list[int]) -> int:
        best = 0
        for bit in range(30, -1, -1):
            best <<= 1
            prefixes = {x >> bit for x in nums}
            candidate = best | 1
            if any(candidate ^ p in prefixes for p in prefixes):
                best = candidate
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findMaximumXOR([3, 10, 5, 25, 2, 8]) == 28
    assert s.findMaximumXOR([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    assert s.findMaximumXOR([0]) == 0
    print("lc421 ok")
