"""LeetCode 1015. Smallest Integer Divisible by K (Medium)
Approach: Track only the remainder of 1, 11, 111, ... mod k; by pigeonhole a zero appears within k steps or never (never if k shares 2 or 5)
Time O(k), space O(1).
"""


class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1
        r = 0
        for length in range(1, k + 1):
            r = (r * 10 + 1) % k
            if r == 0:
                return length
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.smallestRepunitDivByK(1) == 1 and s.smallestRepunitDivByK(2) == -1 and s.smallestRepunitDivByK(3) == 3
    print("lc1015 ok")
