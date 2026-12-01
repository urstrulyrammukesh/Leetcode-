"""LeetCode 1470. Shuffle the Array (Easy)
Approach: Zip the first half with the second half and flatten the pairs
Time O(n), space O(n).
"""


class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        return [x for pair in zip(nums[:n], nums[n:]) for x in pair]


if __name__ == "__main__":
    s = Solution()
    assert s.shuffle([2, 5, 1, 3, 4, 7], 3) == [2, 3, 5, 4, 1, 7]
    assert s.shuffle([1, 1, 2, 2], 2) == [1, 2, 1, 2]
    print("lc1470 ok")
