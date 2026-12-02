"""LeetCode 2485. Find the Pivot Integer (Easy)
Approach: 1+..+x = x+..+n means x*x = n(n+1)/2, so x is the integer square root of the total if it is a perfect square
Time O(1), space O(1).
"""


class Solution:
    def pivotInteger(self, n: int) -> int:
        total = n * (n + 1) // 2
        x = int(total ** 0.5)
        for c in (x - 1, x, x + 1):
            if c > 0 and c * c == total:
                return c
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.pivotInteger(8) == 6 and s.pivotInteger(1) == 1 and s.pivotInteger(4) == -1
    print("lc2485 ok")
