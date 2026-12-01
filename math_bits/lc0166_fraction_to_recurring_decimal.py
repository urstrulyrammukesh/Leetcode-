"""LeetCode 166. Fraction to Recurring Decimal (Medium)
Approach: Long division; remember where each remainder first appeared, and when one repeats wrap the digits since then in brackets
Time O(d), space O(d) where d is the denominator.
"""


class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        n, d = abs(numerator), abs(denominator)
        whole, rem = divmod(n, d)
        if rem == 0:
            return sign + str(whole)
        digits, seen = [], {}
        while rem and rem not in seen:
            seen[rem] = len(digits)
            q, rem = divmod(rem * 10, d)
            digits.append(str(q))
        if rem:
            i = seen[rem]
            digits = digits[:i] + ["("] + digits[i:] + [")"]
        return sign + str(whole) + "." + "".join(digits)


if __name__ == "__main__":
    s = Solution()
    assert s.fractionToDecimal(1, 2) == "0.5"
    assert s.fractionToDecimal(2, 1) == "2"
    assert s.fractionToDecimal(4, 333) == "0.(012)"
    assert s.fractionToDecimal(-50, 8) == "-6.25"
    assert s.fractionToDecimal(1, 6) == "0.1(6)"
    print("lc166 ok")
