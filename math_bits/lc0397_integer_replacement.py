"""LeetCode 397. Integer Replacement (Medium)
Approach: Halve even numbers; for odd ones go to the neighbour divisible by 4 (except 3, which goes down)
Time O(log n), space O(1).
"""


class Solution:
    def integerReplacement(self, n: int) -> int:
        steps = 0
        while n != 1:
            if n % 2 == 0:
                n //= 2
            elif n == 3 or n % 4 == 1:
                n -= 1
            else:
                n += 1
            steps += 1
        return steps


if __name__ == "__main__":
    s = Solution()
    assert s.integerReplacement(8) == 3
    assert s.integerReplacement(7) == 4
    assert s.integerReplacement(4) == 2
    assert s.integerReplacement(2147483647) == 32
    print("lc397 ok")
