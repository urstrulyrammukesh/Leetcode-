"""LeetCode 67. Add Binary (Easy)
Approach: Add from the right like on paper, one bit from each string plus the carry.
Time O(max(m, n)), space O(max(m, n)).
"""


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j, carry = len(a) - 1, len(b) - 1, 0
        out = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(a[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(b[j]) - 48
                j -= 1
            out.append(str(total % 2))
            carry = total // 2
        return "".join(reversed(out))


if __name__ == "__main__":
    s = Solution()
    assert s.addBinary("11", "1") == "100"
    assert s.addBinary("1010", "1011") == "10101"
    assert s.addBinary("0", "0") == "0"
    assert s.addBinary("1111", "1") == "10000"
    print("lc67 ok")
