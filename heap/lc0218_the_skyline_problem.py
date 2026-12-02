"""LeetCode 218. The Skyline Problem (Hard)
Approach: Sweep over every x where a building starts or ends; keep a max-heap of (height, right edge), drop buildings that ended, record height changes
Time O(n log n), space O(n).
"""
import heapq


class Solution:
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:
        xs = sorted({x for b in buildings for x in b[:2]})
        res, heap, i, n = [], [], 0, len(buildings)
        for x in xs:
            while i < n and buildings[i][0] <= x:
                heapq.heappush(heap, (-buildings[i][2], buildings[i][1]))
                i += 1
            while heap and heap[0][1] <= x:
                heapq.heappop(heap)
            h = -heap[0][0] if heap else 0
            if not res or res[-1][1] != h:
                res.append([x, h])
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.getSkyline([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]) == [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
    assert s.getSkyline([[0, 2, 3], [2, 5, 3]]) == [[0, 3], [5, 0]]
    print("lc218 ok")
