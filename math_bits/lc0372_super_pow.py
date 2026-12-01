"""LeetCode 372. Super Pow (Medium)
Approach: Read b digit by digit: a^(10x + d) = (a^x)^10 * a^d, all mod 1337
Time O(len(b)), space O(1).
"""


class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        result = 1
        for d in b:
            result = pow(result, 10, 1337) * pow(a, d, 1337) % 1337
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.superPow(2, [3]) == 8
    assert s.superPow(2, [1, 0]) == 1024
    assert s.superPow(1, [4, 3, 3, 8, 5, 2]) == 1
    assert s.superPow(2147483647, [2, 0, 0]) == 1198
    print("lc372 ok")
