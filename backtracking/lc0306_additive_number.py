"""LeetCode 306. Additive Number (Medium)
Approach: Try every first and second number (no leading zeros), then the rest of the string is forced: keep checking the next sum
Time O(n^3), space O(n).
"""


class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)
        for i in range(1, n):
            for j in range(i + 1, n):
                a, b = num[:i], num[i:j]
                if (len(a) > 1 and a[0] == "0") or (len(b) > 1 and b[0] == "0"):
                    continue
                x, y, k = int(a), int(b), j
                while k < n:
                    z = str(x + y)
                    if not num.startswith(z, k):
                        break
                    k += len(z)
                    x, y = y, int(z)
                if k == n:
                    return True
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.isAdditiveNumber("112358")
    assert s.isAdditiveNumber("199100199")
    assert not s.isAdditiveNumber("1023")
    assert s.isAdditiveNumber("101")
    assert s.isAdditiveNumber("000")
    print("lc306 ok")
