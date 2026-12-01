"""LeetCode 219. Contains Duplicate II (Easy)
Approach: Remember the last index of every value; a repeat within k of that index is the answer.
Time O(n), space O(n).
"""


class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        last = {}
        for i, x in enumerate(nums):
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsNearbyDuplicate([1, 2, 3, 1], 3)
    assert s.containsNearbyDuplicate([1, 0, 1, 1], 1)
    assert not s.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2)
    assert not s.containsNearbyDuplicate([1], 0)
    print("lc219 ok")
