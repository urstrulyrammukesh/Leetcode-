"""LeetCode 334. Increasing Triplet Subsequence (Medium)
Approach: Keep the smallest value seen (first) and the smallest value that has something smaller
before it (second). Any number bigger than second completes a triplet.
Time O(n), space O(1).
"""


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = second = float("inf")
        for x in nums:
            if x <= first:
                first = x
            elif x <= second:
                second = x
            else:
                return True
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.increasingTriplet([1, 2, 3, 4, 5])
    assert not s.increasingTriplet([5, 4, 3, 2, 1])
    assert s.increasingTriplet([2, 1, 5, 0, 4, 6])
    assert not s.increasingTriplet([1, 1, 1])
    assert s.increasingTriplet([20, 100, 10, 12, 5, 13])
    print("lc334 ok")
