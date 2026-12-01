"""LeetCode 233. Number of Digit One (Hard)
Approach: Count the 1s at each place value from the digits above, at and below that place
Time O(log n), space O(1).
"""


class Solution:
    def countDigitOne(self, n: int) -> int:
        count, place = 0, 1
        while place <= n:
            high, cur, low = n // (place * 10), n // place % 10, n % place
            if cur == 0:
                count += high * place
            elif cur == 1:
                count += high * place + low + 1
            else:
                count += (high + 1) * place
            place *= 10
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countDigitOne(13) == 6
    assert s.countDigitOne(0) == 0
    assert s.countDigitOne(100) == 21
    print("lc233 ok")
