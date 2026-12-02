"""LeetCode 728. Self Dividing Numbers (Easy)
Approach: Check every number: no zero digit and divisible by each of its digits
Time O((right - left) * digits), space O(1).
"""


class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        out = []
        for x in range(left, right + 1):
            d = str(x)
            if "0" not in d and all(x % int(c) == 0 for c in d):
                out.append(x)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.selfDividingNumbers(1, 22) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 15, 22]
    assert s.selfDividingNumbers(47, 85) == [48, 55, 66, 77]
    print("lc728 ok")
