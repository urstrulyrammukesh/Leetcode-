"""LeetCode 385. Mini Parser (Medium)
Approach: Scan once with a stack of open lists: '[' opens a list, digits build a number, ',' or ']' closes the number, ']' closes the list
Time O(n), space O(depth).
"""


class Solution:
    def deserialize(self, s: str):
        if s[0] != "[":
            return NestedInteger(int(s))
        stack, num, root = [], "", None
        for ch in s:
            if ch == "[":
                ni = NestedInteger()
                if stack:
                    stack[-1].add(ni)
                stack.append(ni)
            elif ch in ",]":
                if num:
                    stack[-1].add(NestedInteger(int(num)))
                    num = ""
                if ch == "]":
                    root = stack.pop()
            else:
                num += ch
        return root


if __name__ == "__main__":
    s = Solution()
    class NestedInteger:
        def __init__(self, value=None):
            self.v = [] if value is None else value
        def add(self, x):
            self.v.append(x)
        def plain(self):
            return self.v if isinstance(self.v, int) else [x.plain() for x in self.v]
    assert s.deserialize("324").plain() == 324
    assert s.deserialize("[123,[456,[789]]]").plain() == [123, [456, [789]]]
    assert s.deserialize("[-1,[],[2]]").plain() == [-1, [], [2]]
    print("lc385 ok")
