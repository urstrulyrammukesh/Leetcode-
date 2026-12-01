"""LeetCode 952. Largest Component Size by Common Factor (Hard)
Approach: Union each number with its prime factors (as separate keys); the biggest union-find group is the answer
Time O(n sqrt V), space O(n).
"""
from collections import Counter


class Solution:
    def largestComponentSize(self, nums: list[int]) -> int:
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for x in nums:
            n, p = x, 2
            while p * p <= n:
                if n % p == 0:
                    union(x, -p)
                    while n % p == 0:
                        n //= p
                p += 1
            if n > 1:
                union(x, -n)
        return max(Counter(find(x) for x in nums).values())


if __name__ == "__main__":
    s = Solution()
    assert s.largestComponentSize([4, 6, 15, 35]) == 4
    assert s.largestComponentSize([20, 50, 9, 63]) == 2
    assert s.largestComponentSize([2, 3, 6, 7, 4, 12, 21, 39]) == 8
    print("lc952 ok")
