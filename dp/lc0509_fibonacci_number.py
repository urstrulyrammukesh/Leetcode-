"""LeetCode 509. Fibonacci Number (Easy)
Approach: Roll two variables forward n times
Time O(n), space O(1).
"""


class Solution:
    def fib(self, n: int) -> int:
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a


if __name__ == "__main__":
    s = Solution()
    assert s.fib(2) == 1
    assert s.fib(3) == 2
    assert s.fib(4) == 3
    assert s.fib(0) == 0
    print("lc509 ok")
