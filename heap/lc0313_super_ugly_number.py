"""LeetCode 313. Super Ugly Number (Medium)
Approach: Min-heap of (next multiple, prime, index into the ugly list); pop every copy of the smallest value and advance it
Time O(n log k), space O(n + k).
"""
import heapq


class Solution:
    def nthSuperUglyNumber(self, n: int, primes: list[int]) -> int:
        ugly = [1]
        heap = [(p, p, 0) for p in primes]
        heapq.heapify(heap)
        while len(ugly) < n:
            val = heap[0][0]
            ugly.append(val)
            while heap[0][0] == val:
                _, p, i = heapq.heappop(heap)
                heapq.heappush(heap, (p * ugly[i + 1], p, i + 1))
        return ugly[-1]


if __name__ == "__main__":
    s = Solution()
    assert s.nthSuperUglyNumber(12, [2, 7, 13, 19]) == 32
    assert s.nthSuperUglyNumber(1, [2, 3, 5]) == 1
    assert s.nthSuperUglyNumber(10, [2, 3, 5]) == 12
    print("lc313 ok")
