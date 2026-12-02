"""LeetCode 1386. Cinema Seat Allocation (Medium)
Approach: Only rows with reservations matter: store each as a bitmask and test the three 4-seat blocks; empty rows fit 2 families
Time O(r) for r reservations, space O(r).
"""
from collections import defaultdict


class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        rows = defaultdict(int)
        for r, c in reservedSeats:
            if 2 <= c <= 9:
                rows[r] |= 1 << c
        left, mid, right = 0b111100, 0b11110000, 0b1111000000
        total = 2 * (n - len(rows))
        for mask in rows.values():
            if not mask & left and not mask & right:
                total += 2
            elif not mask & left or not mask & right or not mask & mid:
                total += 1
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.maxNumberOfFamilies(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]) == 4
    assert s.maxNumberOfFamilies(4, [[4, 3], [1, 4], [4, 6], [1, 7]]) == 4
    print("lc1386 ok")
