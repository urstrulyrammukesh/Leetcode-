"""LeetCode 523. Continuous Subarray Sum (Medium)
Approach: Prefix sums mod k: the same remainder at two indexes at least 2 apart means a multiple of k between them
Time O(n), space O(min(n, k)).
"""


class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        first = {0: -1}
        running = 0
        for i, x in enumerate(nums):
            running = (running + x) % k
            if running in first:
                if i - first[running] >= 2:
                    return True
            else:
                first[running] = i
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.checkSubarraySum([23, 2, 4, 6, 7], 6)
    assert not s.checkSubarraySum([23, 2, 6, 4, 7], 13)
    assert not s.checkSubarraySum([0], 1)
    assert s.checkSubarraySum([5, 0, 0, 0], 3)
    print("lc523 ok")
