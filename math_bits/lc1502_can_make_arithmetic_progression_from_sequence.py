"""LeetCode 1502. Can Make Arithmetic Progression From Sequence (Easy)
Approach: Sort; every neighbouring difference must equal the first one
Time O(n log n), space O(n).
"""


class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        arr = sorted(arr)
        d = arr[1] - arr[0]
        return all(arr[i + 1] - arr[i] == d for i in range(len(arr) - 1))


if __name__ == "__main__":
    s = Solution()
    assert s.canMakeArithmeticProgression([3, 5, 1]) is True
    assert s.canMakeArithmeticProgression([1, 2, 4]) is False
    print("lc1502 ok")
