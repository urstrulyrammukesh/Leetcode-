"""LeetCode 390. Elimination Game (Medium)
Approach: Track only the head of the list: it moves on every left pass, and on a right pass when the count is odd; the step doubles each round
Time O(log n), space O(1).
"""


class Solution:
    def lastRemaining(self, n: int) -> int:
        head, step, left = 1, 1, True
        while n > 1:
            if left or n % 2 == 1:
                head += step
            n //= 2
            step *= 2
            left = not left
        return head


if __name__ == "__main__":
    s = Solution()
    assert s.lastRemaining(9) == 6
    assert s.lastRemaining(1) == 1
    assert s.lastRemaining(2) == 2
    print("lc390 ok")
