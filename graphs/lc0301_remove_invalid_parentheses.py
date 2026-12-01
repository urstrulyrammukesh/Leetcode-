"""LeetCode 301. Remove Invalid Parentheses (Hard)
Approach: BFS by number of removals: the first level that has valid strings is the answer
Time O(n * 2^n) worst case, space O(2^n).
"""


class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        def valid(t: str) -> bool:
            bal = 0
            for ch in t:
                if ch == "(":
                    bal += 1
                elif ch == ")":
                    bal -= 1
                    if bal < 0:
                        return False
            return bal == 0

        level = {s}
        while level:
            good = [t for t in level if valid(t)]
            if good:
                return good
            level = {t[:i] + t[i + 1:] for t in level for i in range(len(t)) if t[i] in "()"}
        return [""]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.removeInvalidParentheses("()())()")) == ["(())()", "()()()"]
    assert sorted(s.removeInvalidParentheses("(a)())()")) == ["(a())()", "(a)()()"]
    assert s.removeInvalidParentheses(")(") == [""]
    print("lc301 ok")
