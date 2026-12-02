"""LeetCode 282. Expression Add Operators (Hard)
Approach: Backtrack over every split of the digits; for '*' undo the last operand (value - last + last * cur); skip numbers with a leading zero
Time O(4^n), space O(n) recursion.
"""


class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        out = []

        def go(i, expr, value, last):
            if i == len(num):
                if value == target:
                    out.append(expr)
                return
            for j in range(i, len(num)):
                if j > i and num[i] == "0":
                    break
                part = num[i:j + 1]
                v = int(part)
                if i == 0:
                    go(j + 1, part, v, v)
                else:
                    go(j + 1, expr + "+" + part, value + v, v)
                    go(j + 1, expr + "-" + part, value - v, -v)
                    go(j + 1, expr + "*" + part, value - last + last * v, last * v)

        go(0, "", 0, 0)
        return out


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.addOperators("123", 6)) == ["1*2*3", "1+2+3"]
    assert sorted(s.addOperators("232", 8)) == ["2*3+2", "2+3*2"]
    assert s.addOperators("3456237490", 9191) == []
    assert sorted(s.addOperators("105", 5)) == ["1*0+5", "10-5"]
    print("lc282 ok")
