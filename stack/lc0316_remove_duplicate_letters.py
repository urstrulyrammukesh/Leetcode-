"""LeetCode 316. Remove Duplicate Letters (Medium)
Approach: Monotonic stack: pop a bigger letter if it appears again later, then push the current letter once
Time O(n), space O(1) (26 letters).
"""


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {ch: i for i, ch in enumerate(s)}
        stack, used = [], set()
        for i, ch in enumerate(s):
            if ch in used:
                continue
            while stack and stack[-1] > ch and last[stack[-1]] > i:
                used.remove(stack.pop())
            stack.append(ch)
            used.add(ch)
        return "".join(stack)


if __name__ == "__main__":
    s = Solution()
    assert s.removeDuplicateLetters("bcabc") == "abc"
    assert s.removeDuplicateLetters("cbacdcbc") == "acdb"
    print("lc316 ok")
