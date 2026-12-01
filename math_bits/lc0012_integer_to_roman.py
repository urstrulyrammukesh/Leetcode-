"""LeetCode 12. Integer to Roman (Medium)
Approach: Greedy from the biggest value down, with the subtractive pairs (CM, CD, XC, XL, IX, IV)
in the table, so each step takes the largest symbol that still fits.
Time O(1) (at most 15 symbols), space O(1).
"""


class Solution:
    def intToRoman(self, num: int) -> str:
        table = [
            (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
        ]
        out = []
        for value, symbol in table:
            count, num = divmod(num, value)
            out.append(symbol * count)
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.intToRoman(3749) == "MMMDCCXLIX"
    assert s.intToRoman(58) == "LVIII"
    assert s.intToRoman(1994) == "MCMXCIV"
    assert s.intToRoman(4) == "IV"
    assert s.intToRoman(3999) == "MMMCMXCIX"
    print("lc12 ok")
