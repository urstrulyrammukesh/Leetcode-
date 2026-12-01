"""LeetCode 3115. Maximum Prime Difference (Medium)
Approach: Values are at most 100, so precompute the primes; the answer is the last prime index minus the first
Time O(n), space O(1).
"""


class Solution:
    def maximumPrimeDifference(self, nums: list[int]) -> int:
        primes = {x for x in range(2, 101) if all(x % d for d in range(2, int(x ** 0.5) + 1))}
        idx = [i for i, x in enumerate(nums) if x in primes]
        return idx[-1] - idx[0]


if __name__ == "__main__":
    s = Solution()
    assert s.maximumPrimeDifference([4, 2, 9, 5, 3]) == 3
    assert s.maximumPrimeDifference([4, 8, 2, 8]) == 0
    print("lc3115 ok")
