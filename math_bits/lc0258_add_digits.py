"""LeetCode 258. Add Digits (Easy)
Approach: Digital root: a number and its digit sum leave the same remainder mod 9, so the answer
is 0 for 0, and otherwise 1 + (num - 1) % 9. No loop needed.
Time O(1), space O(1).
"""


class Solution:
    def addDigits(self, num: int) -> int:
        return 0 if num == 0 else 1 + (num - 1) % 9


def slow(num):
    while num >= 10:
        num = sum(int(d) for d in str(num))
    return num


if __name__ == "__main__":
    s = Solution()
    assert s.addDigits(38) == 2
    assert s.addDigits(0) == 0
    assert all(s.addDigits(n) == slow(n) for n in range(0, 5000))
    print("lc258 ok")
