"""LeetCode 1249. Minimum Remove to Make Valid Parentheses (Medium)
Approach: Stack of open-bracket indexes: drop a ')' with no partner, and drop every '(' still on the stack at the end
Time O(n), space O(n).
"""


class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        chars = list(s)
        stack = []
        for i, ch in enumerate(chars):
            if ch == "(":
                stack.append(i)
            elif ch == ")":
                if stack:
                    stack.pop()
                else:
                    chars[i] = ""
        for i in stack:
            chars[i] = ""
        return "".join(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.minRemoveToMakeValid("lee(t(c)o)de)") == "lee(t(c)o)de"
    assert s.minRemoveToMakeValid("a)b(c)d") == "ab(c)d"
    assert s.minRemoveToMakeValid("))((") == ""
    print("lc1249 ok")
