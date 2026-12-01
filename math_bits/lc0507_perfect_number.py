"""LeetCode 507. Perfect Number (Easy)
Approach: Add divisor pairs (d, num // d) up to sqrt(num), starting from 1
Time O(sqrt n), space O(1).
"""


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num < 2:
            return False
        total, d = 1, 2
        while d * d <= num:
            if num % d == 0:
                total += d
                if d * d != num:
                    total += num // d
            d += 1
        return total == num


if __name__ == "__main__":
    s = Solution()
    assert s.checkPerfectNumber(28)
    assert s.checkPerfectNumber(6)
    assert not s.checkPerfectNumber(7)
    assert not s.checkPerfectNumber(1)
    print("lc507 ok")
