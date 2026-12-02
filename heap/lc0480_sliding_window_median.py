"""LeetCode 480. Sliding Window Median (Hard)
Approach: Two heaps (max-heap low half, min-heap high half) with lazy deletion: removed values are only popped when they reach a top
Time O(n log n), space O(n).
"""
import heapq
from collections import defaultdict


class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        lo, hi = [], []
        delayed = defaultdict(int)
        size = [0, 0]

        def prune(h, sign):
            while h and delayed[sign * h[0]]:
                delayed[sign * h[0]] -= 1
                heapq.heappop(h)

        def balance():
            if size[0] > size[1] + 1:
                heapq.heappush(hi, -heapq.heappop(lo))
                size[0] -= 1
                size[1] += 1
                prune(lo, -1)
            elif size[0] < size[1]:
                heapq.heappush(lo, -heapq.heappop(hi))
                size[1] -= 1
                size[0] += 1
                prune(hi, 1)

        def add(x):
            if not lo or x <= -lo[0]:
                heapq.heappush(lo, -x)
                size[0] += 1
            else:
                heapq.heappush(hi, x)
                size[1] += 1
            balance()

        def remove(x):
            delayed[x] += 1
            if x <= -lo[0]:
                size[0] -= 1
                if x == -lo[0]:
                    prune(lo, -1)
            else:
                size[1] -= 1
                if hi and x == hi[0]:
                    prune(hi, 1)
            balance()

        def median():
            return float(-lo[0]) if k % 2 else (-lo[0] + hi[0]) / 2

        for i in range(k):
            add(nums[i])
        out = [median()]
        for i in range(k, len(nums)):
            add(nums[i])
            remove(nums[i - k])
            out.append(median())
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [1, -1, -1, 3, 5, 6]
    assert s.medianSlidingWindow([1, 2, 3, 4, 2, 3, 1, 4, 2], 3) == [2, 3, 3, 3, 2, 3, 2]
    assert s.medianSlidingWindow([1, 4, 2, 3], 4) == [2.5]
    import random, statistics
    for _ in range(300):
        a = [random.randint(-4, 4) for _ in range(random.randint(1, 15))]
        k = random.randint(1, len(a))
        assert s.medianSlidingWindow(a, k) == [float(statistics.median(a[i:i + k])) for i in range(len(a) - k + 1)], (a, k)
    print("lc480 ok")
