"""LeetCode 164. Maximum Gap (Medium)
Approach: Bucket sort with bucket size (max-min)/(n-1): the biggest gap is always between buckets, so compare each bucket's min with the previous bucket's max
Time O(n), space O(n).
"""


class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0
        lo, hi = min(nums), max(nums)
        if lo == hi:
            return 0
        size = max(1, (hi - lo) // (len(nums) - 1))
        count = (hi - lo) // size + 1
        mins = [None] * count
        maxs = [None] * count
        for x in nums:
            b = (x - lo) // size
            mins[b] = x if mins[b] is None else min(mins[b], x)
            maxs[b] = x if maxs[b] is None else max(maxs[b], x)
        best, prev = 0, lo
        for b in range(count):
            if mins[b] is not None:
                best = max(best, mins[b] - prev)
                prev = maxs[b]
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maximumGap([3, 6, 9, 1]) == 3
    assert s.maximumGap([10]) == 0
    assert s.maximumGap([1, 1, 1]) == 0
    assert s.maximumGap([1, 10000000]) == 9999999
    print("lc164 ok")
