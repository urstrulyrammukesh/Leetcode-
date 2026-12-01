"""LeetCode 400. Nth Digit (Medium)
Approach: Skip whole blocks (9 one-digit numbers, 90 two-digit, ...) until n falls inside one, then index into that number
Time O(log n), space O(1).
"""


class Solution:
    def findNthDigit(self, n: int) -> int:
        length, count, start = 1, 9, 1
        while n > length * count:
            n -= length * count
            length += 1
            count *= 10
            start *= 10
        num = start + (n - 1) // length
        return int(str(num)[(n - 1) % length])


if __name__ == "__main__":
    s = Solution()
    assert s.findNthDigit(3) == 3
    assert s.findNthDigit(11) == 0
    assert s.findNthDigit(10) == 1
    print("lc400 ok")
