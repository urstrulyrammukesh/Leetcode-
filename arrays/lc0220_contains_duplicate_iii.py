"""LeetCode 220. Contains Duplicate III (Hard)
Approach: Buckets of width valueDiff+1 over a sliding window of indexDiff items; a match is in the same or a neighbouring bucket
Time O(n), space O(indexDiff).
"""


class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        width = valueDiff + 1
        buckets = {}
        for i, x in enumerate(nums):
            b = x // width
            if b in buckets:
                return True
            if b - 1 in buckets and x - buckets[b - 1] <= valueDiff:
                return True
            if b + 1 in buckets and buckets[b + 1] - x <= valueDiff:
                return True
            buckets[b] = x
            if i >= indexDiff:
                del buckets[nums[i - indexDiff] // width]
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsNearbyAlmostDuplicate([1, 2, 3, 1], 3, 0)
    assert not s.containsNearbyAlmostDuplicate([1, 5, 9, 1, 5, 9], 2, 3)
    assert s.containsNearbyAlmostDuplicate([-3, 3], 2, 6)
    print("lc220 ok")
