"""LeetCode 525. Contiguous Array (Medium)
Approach: Count 1 as +1 and 0 as -1. A subarray has equal 0s and 1s when the running sum is the
same at both ends; remember the first index of every running sum.
Time O(n), space O(n).
"""


class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        first = {0: -1}
        best = running = 0
        for i, x in enumerate(nums):
            running += 1 if x == 1 else -1
            if running in first:
                best = max(best, i - first[running])
            else:
                first[running] = i
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxLength([0, 1]) == 2
    assert s.findMaxLength([0, 1, 0]) == 2
    assert s.findMaxLength([0, 1, 1, 1, 1, 1, 0, 0, 0]) == 6
    assert s.findMaxLength([1, 1, 1]) == 0
    print("lc525 ok")
