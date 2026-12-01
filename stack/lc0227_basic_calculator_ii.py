"""LeetCode 227. Basic Calculator II (Medium)
Approach: Read numbers left to right and remember the operator before each one. + and - push
the number (or its negative) on a stack; * and / combine it right away with the top of the
stack (division truncates toward zero). The answer is the sum of the stack.
Time O(n), space O(n).
"""


class Solution:
    def calculate(self, s: str) -> int:
        stack, number, op = [], 0, "+"
        for i, ch in enumerate(s):
            if ch.isdigit():
                number = number * 10 + int(ch)
            if (not ch.isdigit() and ch != " ") or i == len(s) - 1:
                if op == "+":
                    stack.append(number)
                elif op == "-":
                    stack.append(-number)
                elif op == "*":
                    stack.append(stack.pop() * number)
                else:
                    stack.append(int(stack.pop() / number))
                op, number = ch, 0
        return sum(stack)


if __name__ == "__main__":
    s = Solution()
    assert s.calculate("3+2*2") == 7
    assert s.calculate(" 3/2 ") == 1
    assert s.calculate(" 3+5 / 2 ") == 5
    assert s.calculate("14-3/2") == 13
    assert s.calculate("1-1-1") == -1
    assert s.calculate("42") == 42
    print("lc227 ok")
