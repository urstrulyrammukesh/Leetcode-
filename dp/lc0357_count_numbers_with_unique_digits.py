"""LeetCode 357. Count Numbers with Unique Digits (Medium)
Approach: Count by length: 9 choices for the first digit, then 9, 8, 7 ... for the next ones; add them up
Time O(n), space O(1).
"""


class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        total, choices = 1, 9
        for i in range(n):
            total += choices
            choices *= 9 - i
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.countNumbersWithUniqueDigits(2) == 91
    assert s.countNumbersWithUniqueDigits(0) == 1
    assert s.countNumbersWithUniqueDigits(3) == 739
    print("lc357 ok")
