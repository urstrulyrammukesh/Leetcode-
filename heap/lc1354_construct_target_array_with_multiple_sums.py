"""LeetCode 1354. Construct Target Array With Multiple Sums (Hard)
Approach: Work backwards with a max-heap: the largest value was built last, so undo it with largest % (sum of the rest)
Time O(n log n log max), space O(n).
"""
import heapq


class Solution:
    def isPossible(self, target: list[int]) -> bool:
        total = sum(target)
        heap = [-x for x in target]
        heapq.heapify(heap)
        while True:
            x = -heapq.heappop(heap)
            rest = total - x
            if x == 1 or rest == 1:
                return True
            if rest == 0 or x < rest or x % rest == 0:
                return False
            x %= rest
            total = rest + x
            heapq.heappush(heap, -x)


if __name__ == "__main__":
    s = Solution()
    assert s.isPossible([9, 3, 5])
    assert not s.isPossible([1, 1, 1, 2])
    assert s.isPossible([8, 5])
    print("lc1354 ok")
