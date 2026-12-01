"""LeetCode 485. Max Consecutive Ones (Easy)
Approach: Count the current run of 1s, reset it on a 0, and keep the longest run seen.
Time O(n), space O(1).
"""


class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        best = run = 0
        for x in nums:
            run = run + 1 if x == 1 else 0
            best = max(best, run)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert s.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
    assert s.findMaxConsecutiveOnes([0]) == 0
    print("lc485 ok")
