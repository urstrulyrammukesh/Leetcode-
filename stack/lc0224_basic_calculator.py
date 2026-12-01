"""LeetCode 224. Basic Calculator (Hard)
Approach: Running result and sign; on '(' push (result, sign) and start fresh, on ')' fold the inner result back in
Time O(n), space O(n).
"""


class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        result, num, sign = 0, 0, 1
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch in "+-":
                result += sign * num
                num, sign = 0, (1 if ch == "+" else -1)
            elif ch == "(":
                stack.append((result, sign))
                result, sign = 0, 1
            elif ch == ")":
                result += sign * num
                num = 0
                prev, prev_sign = stack.pop()
                result = prev + prev_sign * result
        return result + sign * num


if __name__ == "__main__":
    s = Solution()
    assert s.calculate("1 + 1") == 2
    assert s.calculate(" 2-1 + 2 ") == 3
    assert s.calculate("(1+(4+5+2)-3)+(6+8)") == 23
    assert s.calculate("-(2+3)") == -5
    print("lc224 ok")
