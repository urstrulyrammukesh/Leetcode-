"""LeetCode 273. Integer to English Words (Hard)
Approach: Split into groups of three digits (billion, million, thousand, rest) and spell each group with the same helper
Time O(1), space O(1).
"""


class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"
        ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
                "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen",
                "Eighteen", "Nineteen"]
        tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

        def under_thousand(n: int) -> list[str]:
            words = []
            if n >= 100:
                words += [ones[n // 100], "Hundred"]
                n %= 100
            if n >= 20:
                words.append(tens[n // 10])
                n %= 10
            if n:
                words.append(ones[n])
            return words

        words = []
        for value, name in ((10**9, "Billion"), (10**6, "Million"), (1000, "Thousand"), (1, "")):
            chunk, num = divmod(num, value)
            if chunk:
                words += under_thousand(chunk)
                if name:
                    words.append(name)
        return " ".join(words)


if __name__ == "__main__":
    s = Solution()
    assert s.numberToWords(123) == "One Hundred Twenty Three"
    assert s.numberToWords(12345) == "Twelve Thousand Three Hundred Forty Five"
    assert s.numberToWords(1234567) == "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
    assert s.numberToWords(1000010) == "One Million Ten"
    assert s.numberToWords(0) == "Zero"
    print("lc273 ok")
