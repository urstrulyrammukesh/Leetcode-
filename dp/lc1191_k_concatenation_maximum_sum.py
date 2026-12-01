"""LeetCode 1191. K-Concatenation Maximum Sum (Medium)
Approach: Kadane on two copies; if the whole array sums positive, the k-2 middle copies add their full sum
Time O(n), space O(n).
"""


class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        mod = 10**9 + 7

        def kadane(a):
            best = cur = 0
            for x in a:
                cur = max(0, cur + x)
                best = max(best, cur)
            return best

        if k == 1:
            return kadane(arr) % mod
        two = kadane(arr * 2)
        total = sum(arr)
        if total > 0:
            return (two + (k - 2) * total) % mod
        return two % mod


if __name__ == "__main__":
    s = Solution()
    assert s.kConcatenationMaxSum([1, 2], 3) == 9
    assert s.kConcatenationMaxSum([1, -2, 1], 5) == 2
    assert s.kConcatenationMaxSum([-1, -2], 7) == 0
    print("lc1191 ok")
