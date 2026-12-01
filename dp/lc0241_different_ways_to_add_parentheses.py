"""LeetCode 241. Different Ways to Add Parentheses (Medium)
Approach: Divide and conquer: split at every operator, compute all results of the left and right
parts recursively, and combine every pair. Memoise by substring.
Time and space exponential in the number of operators (Catalan), small for the given limits.
"""
from functools import lru_cache


class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        @lru_cache(maxsize=None)
        def ways(expr: str) -> tuple:
            if expr.isdigit():
                return (int(expr),)
            out = []
            for i, ch in enumerate(expr):
                if ch in "+-*":
                    for a in ways(expr[:i]):
                        for b in ways(expr[i + 1 :]):
                            out.append(a + b if ch == "+" else a - b if ch == "-" else a * b)
            return tuple(out)

        return list(ways(expression))


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.diffWaysToCompute("2-1-1")) == [0, 2]
    assert sorted(s.diffWaysToCompute("2*3-4*5")) == [-34, -14, -10, -10, 10]
    assert s.diffWaysToCompute("11") == [11]
    print("lc241 ok")
