"""LeetCode 492. Construct the Rectangle (Easy)
Approach: Start the width at isqrt(area) and step down to the first divisor
Time O(sqrt(area)), space O(1).
"""
from math import isqrt


class Solution:
    def constructRectangle(self, area: int) -> list[int]:
        w = isqrt(area)
        while area % w:
            w -= 1
        return [area // w, w]


if __name__ == "__main__":
    s = Solution()
    assert s.constructRectangle(4) == [2, 2]
    assert s.constructRectangle(37) == [37, 1]
    assert s.constructRectangle(122122) == [427, 286]
    print("lc492 ok")
