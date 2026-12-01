"""LeetCode 476. Number Complement (Easy)
Approach: XOR with a mask of ones as long as the number's bit length
Time O(1), space O(1).
"""


class Solution:
    def findComplement(self, num: int) -> int:
        return num ^ ((1 << num.bit_length()) - 1)


if __name__ == "__main__":
    s = Solution()
    assert s.findComplement(5) == 2
    assert s.findComplement(1) == 0
    print("lc476 ok")
