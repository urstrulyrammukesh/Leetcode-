"""LeetCode 453. Minimum Moves to Equal Array Elements (Medium)
Approach: Adding 1 to n-1 items equals taking 1 from one item, so bring everything down to the minimum
Time O(n), space O(1).
"""


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        return sum(nums) - min(nums) * len(nums)


if __name__ == "__main__":
    s = Solution()
    assert s.minMoves([1, 2, 3]) == 3
    assert s.minMoves([1, 1, 1]) == 0
    print("lc453 ok")
