"""LeetCode 223. Rectangle Area (Medium)
Approach: Area of both rectangles minus the overlap. The overlap's width and height are
min(right edges) - max(left edges) and the same for top and bottom, or 0 if negative.
Time O(1), space O(1).
"""


class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        overlap_w = max(0, min(ax2, bx2) - max(ax1, bx1))
        overlap_h = max(0, min(ay2, by2) - max(ay1, by1))
        return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - overlap_w * overlap_h


if __name__ == "__main__":
    s = Solution()
    assert s.computeArea(-3, 0, 3, 4, 0, -1, 9, 2) == 45
    assert s.computeArea(-2, -2, 2, 2, -2, -2, 2, 2) == 16
    assert s.computeArea(0, 0, 1, 1, 2, 2, 3, 3) == 2
    print("lc223 ok")
