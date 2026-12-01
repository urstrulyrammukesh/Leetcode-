"""LeetCode 537. Complex Number Multiplication (Medium)
Approach: Parse a+bi and c+di, then (ac - bd) + (ad + bc)i
Time O(1), space O(1).
"""


class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        a, b = map(int, num1[:-1].split("+"))
        c, d = map(int, num2[:-1].split("+"))
        return f"{a * c - b * d}+{a * d + b * c}i"


if __name__ == "__main__":
    s = Solution()
    assert s.complexNumberMultiply("1+1i", "1+1i") == "0+2i"
    assert s.complexNumberMultiply("1+-1i", "1+-1i") == "0+-2i"
    print("lc537 ok")
