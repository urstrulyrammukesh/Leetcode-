"""LeetCode 303. Range Sum Query - Immutable (Easy)
Approach: Prefix sums: prefix[i] is the sum of the first i numbers, so the sum of left..right
is prefix[right + 1] - prefix[left].
Time O(n) to build, O(1) per query; space O(n).
"""


class NumArray:
    def __init__(self, nums: list[int]):
        self.prefix = [0]
        for x in nums:
            self.prefix.append(self.prefix[-1] + x)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


if __name__ == "__main__":
    arr = NumArray([-2, 0, 3, -5, 2, -1])
    assert arr.sumRange(0, 2) == 1
    assert arr.sumRange(2, 5) == -1
    assert arr.sumRange(0, 5) == -3
    assert NumArray([7]).sumRange(0, 0) == 7
    print("lc303 ok")
