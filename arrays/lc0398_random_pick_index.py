"""LeetCode 398. Random Pick Index (Medium)
Approach: Precompute value -> list of indexes once; each pick is a random choice from that list
Time O(n) build, O(1) pick; space O(n).
"""
import random
from collections import defaultdict


class Solution:
    def __init__(self, nums: list[int]):
        self.pos = defaultdict(list)
        for i, x in enumerate(nums):
            self.pos[x].append(i)

    def pick(self, target: int) -> int:
        return random.choice(self.pos[target])


if __name__ == "__main__":
    sol = Solution([1, 2, 3, 3, 3])
    assert {sol.pick(3) for _ in range(300)} == {2, 3, 4}
    assert sol.pick(1) == 0
    print("lc398 ok")
