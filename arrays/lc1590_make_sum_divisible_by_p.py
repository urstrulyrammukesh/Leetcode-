"""LeetCode 1590. Make Sum Divisible by P (Medium)
Approach: Remove the shortest subarray whose sum % p equals total % p: prefix sums mod p with the last index of each remainder
Time O(n), space O(n).
"""


class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        need = sum(nums) % p
        if need == 0:
            return 0
        last = {0: -1}
        cur, best = 0, len(nums)
        for i, x in enumerate(nums):
            cur = (cur + x) % p
            want = (cur - need) % p
            if want in last:
                best = min(best, i - last[want])
            last[cur] = i
        return best if best < len(nums) else -1


if __name__ == "__main__":
    s = Solution()
    assert s.minSubarray([3, 1, 4, 2], 6) == 1
    assert s.minSubarray([6, 3, 5, 2], 9) == 2
    assert s.minSubarray([1, 2, 3], 3) == 0
    assert s.minSubarray([1, 2, 3], 7) == -1
    print("lc1590 ok")
