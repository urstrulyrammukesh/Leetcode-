"""LeetCode 1545. Find Kth Bit in Nth Binary String (Medium)
Approach: S_n = S_(n-1) + 1 + reverse(invert(S_(n-1))): fold k into the left half, flipping a bit each time it was on the right
Time O(n), space O(1).
"""


class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        flip = 0
        while n > 1:
            mid = 1 << (n - 1)
            if k == mid:
                return str(1 ^ flip)
            if k > mid:
                k = 2 * mid - k
                flip ^= 1
            n -= 1
        return str(flip)


if __name__ == "__main__":
    s = Solution()
    assert s.findKthBit(3, 1) == "0"
    assert s.findKthBit(4, 11) == "1"
    assert s.findKthBit(3, 4) == "1"
    print("lc1545 ok")
