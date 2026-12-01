"""LeetCode 415. Add Strings (Easy)
Approach: Add digit by digit from the right with a carry, without turning the strings into ints.
Time O(max(m, n)), space O(max(m, n)).
"""


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j, carry = len(num1) - 1, len(num2) - 1, 0
        out = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(num1[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(num2[j]) - 48
                j -= 1
            carry, digit = divmod(total, 10)
            out.append(str(digit))
        return "".join(reversed(out))


if __name__ == "__main__":
    s = Solution()
    assert s.addStrings("11", "123") == "134"
    assert s.addStrings("456", "77") == "533"
    assert s.addStrings("0", "0") == "0"
    assert s.addStrings("999", "1") == "1000"
    print("lc415 ok")
