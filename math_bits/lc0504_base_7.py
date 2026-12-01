"""LeetCode 504. Base 7 (Easy)
Approach: Repeated divmod by 7 on the absolute value, then add the sign
Time O(log n), space O(log n).
"""


class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        sign, n, digits = "-" if num < 0 else "", abs(num), []
        while n:
            n, r = divmod(n, 7)
            digits.append(str(r))
        return sign + "".join(reversed(digits))


if __name__ == "__main__":
    s = Solution()
    assert s.convertToBase7(100) == "202"
    assert s.convertToBase7(-7) == "-10"
    assert s.convertToBase7(0) == "0"
    print("lc504 ok")
