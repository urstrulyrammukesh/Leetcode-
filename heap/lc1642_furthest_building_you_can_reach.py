"""LeetCode 1642. Furthest Building You Can Reach (Medium)
Approach: Use ladders on the biggest climbs. Keep a min-heap of the climbs that got a ladder;
when there are more climbs than ladders, pay the smallest one with bricks.
Hinglish: ladder sabse bade jump ke liye bachao; jab ladders kam pad jaayein to sabse chhota jump bricks se bharo.
Time O(n log L), space O(L) where L = ladders.
"""
import heapq


class Solution:
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:
        heap = []
        for i in range(len(heights) - 1):
            climb = heights[i + 1] - heights[i]
            if climb <= 0:
                continue
            heapq.heappush(heap, climb)
            if len(heap) > ladders:
                bricks -= heapq.heappop(heap)
                if bricks < 0:
                    return i
        return len(heights) - 1


if __name__ == "__main__":
    s = Solution()
    assert s.furthestBuilding([4, 2, 7, 6, 9, 14, 12], 5, 1) == 4
    assert s.furthestBuilding([4, 12, 2, 7, 3, 18, 20, 3, 19], 10, 2) == 7
    assert s.furthestBuilding([14, 3, 19, 3], 17, 0) == 3
    assert s.furthestBuilding([1, 2], 0, 0) == 0
    print("lc1642 ok")
