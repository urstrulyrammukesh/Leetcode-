"""LeetCode 495. Teemo Attacking (Easy)
Approach: Each attack adds min(duration, gap to the next attack); the last one adds the full duration
Time O(n), space O(1).
"""


class Solution:
    def findPoisonedDuration(self, timeSeries: list[int], duration: int) -> int:
        total = 0
        for a, b in zip(timeSeries, timeSeries[1:]):
            total += min(duration, b - a)
        return total + duration


if __name__ == "__main__":
    s = Solution()
    assert s.findPoisonedDuration([1, 4], 2) == 4
    assert s.findPoisonedDuration([1, 2], 2) == 3
    print("lc495 ok")
