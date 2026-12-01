"""LeetCode 43. Multiply Strings (Medium)
Approach: Grade-school multiplication. Digit i of num1 times digit j of num2 lands in positions
i + j and i + j + 1 of the result; add it there and carry. No int() on the whole strings.
Time O(m * n), space O(m + n).
"""


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        result = [0] * (len(num1) + len(num2))
        for i in range(len(num1) - 1, -1, -1):
            for j in range(len(num2) - 1, -1, -1):
                product = (ord(num1[i]) - 48) * (ord(num2[j]) - 48) + result[i + j + 1]
                result[i + j + 1] = product % 10
                result[i + j] += product // 10
        start = 0
        while start < len(result) - 1 and result[start] == 0:
            start += 1
        return "".join(map(str, result[start:]))


if __name__ == "__main__":
    s = Solution()
    assert s.multiply("2", "3") == "6"
    assert s.multiply("123", "456") == "56088"
    assert s.multiply("0", "52") == "0"
    assert s.multiply("999", "999") == "998001"
    assert s.multiply("123456789", "987654321") == str(123456789 * 987654321)
    print("lc43 ok")
