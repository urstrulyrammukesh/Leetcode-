"""LeetCode 414. Third Maximum Number (Easy)
Approach: Distinct values sorted high to low; the third one if it exists, else the largest
Time O(n log n), space O(n).
"""


class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        distinct = sorted(set(nums), reverse=True)
        return distinct[2] if len(distinct) >= 3 else distinct[0]


if __name__ == "__main__":
    s = Solution()
    assert s.thirdMax([3, 2, 1]) == 1
    assert s.thirdMax([1, 2]) == 2
    assert s.thirdMax([2, 2, 3, 1]) == 1
    print("lc414 ok")
