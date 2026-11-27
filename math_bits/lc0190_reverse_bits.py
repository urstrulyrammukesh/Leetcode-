"""LeetCode 190. Reverse Bits (Easy)
Approach: 32 times: shift the answer left, copy n's lowest bit into it, shift n right.
Hinglish: n ka last bit uthao aur answer ke end mein jodo; 32 baar karo to bits ulte ho jaate hain.
Time O(32) = O(1), space O(1).
"""


class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for _ in range(32):
            res = (res << 1) | (n & 1)
            n >>= 1
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.reverseBits(0b00000010100101000001111010011100) == 964176192
    assert s.reverseBits(0b11111111111111111111111111111101) == 3221225471
    assert s.reverseBits(0) == 0
    assert s.reverseBits(1) == 2 ** 31
    print("lc190 ok")
