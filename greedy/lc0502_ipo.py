"""LeetCode 502. IPO (Hard)
Approach: Sort projects by capital; each round push every project you can now afford into a max-heap of profits and take the best one
Time O(n log n + k log n), space O(n).
"""
import heapq


class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:
        projects = sorted(zip(capital, profits))
        heap, i = [], 0
        for _ in range(k):
            while i < len(projects) and projects[i][0] <= w:
                heapq.heappush(heap, -projects[i][1])
                i += 1
            if not heap:
                break
            w -= heapq.heappop(heap)
        return w


if __name__ == "__main__":
    s = Solution()
    assert s.findMaximizedCapital(2, 0, [1, 2, 3], [0, 1, 1]) == 4
    assert s.findMaximizedCapital(3, 0, [1, 2, 3], [0, 1, 2]) == 6
    assert s.findMaximizedCapital(1, 0, [1, 2, 3], [1, 1, 2]) == 0
    print("lc502 ok")
