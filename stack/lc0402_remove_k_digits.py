"""LeetCode 402. Remove K Digits (Medium)
Approach: Monotonic increasing stack. While the last kept digit is bigger than the new one
and we may still remove, pop it. Remove any leftover k from the end, then strip leading zeros.
Hinglish: left side ke digits sabse zyada matter karte hain, isliye bada digit pehle hatao jab uske baad chhota aaye.
Time O(n), space O(n).
"""


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for d in num:
            while k and stack and stack[-1] > d:
                stack.pop()
                k -= 1
            stack.append(d)
        if k:
            stack = stack[:-k]
        return "".join(stack).lstrip("0") or "0"


if __name__ == "__main__":
    s = Solution()
    assert s.removeKdigits("1432219", 3) == "1219"
    assert s.removeKdigits("10200", 1) == "200"
    assert s.removeKdigits("10", 2) == "0"
    assert s.removeKdigits("112", 1) == "11"
    assert s.removeKdigits("9", 1) == "0"
    print("lc402 ok")
