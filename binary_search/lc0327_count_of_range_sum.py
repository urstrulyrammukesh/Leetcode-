"""LeetCode 327. Count of Range Sum (Hard)
Approach: Prefix sums + merge sort: while both halves are sorted, two moving pointers count right-half prefixes within [lower, upper] of each left one
Time O(n log^2 n), space O(n).
"""


class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        pre = [0]
        for x in nums:
            pre.append(pre[-1] + x)

        def sort(lo, hi):
            if hi - lo <= 1:
                return 0
            mid = (lo + hi) // 2
            cnt = sort(lo, mid) + sort(mid, hi)
            j = k = mid
            for i in range(lo, mid):
                while j < hi and pre[j] - pre[i] < lower:
                    j += 1
                while k < hi and pre[k] - pre[i] <= upper:
                    k += 1
                cnt += k - j
            pre[lo:hi] = sorted(pre[lo:hi])
            return cnt

        return sort(0, len(pre))


if __name__ == "__main__":
    s = Solution()
    assert s.countRangeSum([-2, 5, -1], -2, 2) == 3
    assert s.countRangeSum([0], 0, 0) == 1
    import random
    for _ in range(200):
        a = [random.randint(-5, 5) for _ in range(random.randint(1, 12))]
        lo = random.randint(-6, 3); hi = lo + random.randint(0, 6)
        brute = sum(lo <= sum(a[i:j + 1]) <= hi for i in range(len(a)) for j in range(i, len(a)))
        assert s.countRangeSum(a, lo, hi) == brute
    print("lc327 ok")
