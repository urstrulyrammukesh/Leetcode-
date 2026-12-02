"""LeetCode 384. Shuffle an Array (Medium)
Approach: Fisher-Yates: from the end, swap each position with a random position at or before it
Time O(n) per shuffle, space O(n).
"""
import random


class Solution:
    def __init__(self, nums: list[int]):
        self.orig = nums[:]
        self.arr = nums[:]

    def reset(self) -> list[int]:
        self.arr = self.orig[:]
        return self.arr

    def shuffle(self) -> list[int]:
        a = self.arr
        for i in range(len(a) - 1, 0, -1):
            j = random.randint(0, i)
            a[i], a[j] = a[j], a[i]
        return a


if __name__ == "__main__":
    sol = Solution([1, 2, 3])
    seen = {tuple(sol.shuffle()) for _ in range(500)}
    assert len(seen) == 6 and all(sorted(p) == [1, 2, 3] for p in seen)
    assert sol.reset() == [1, 2, 3]
    print("lc384 ok")
