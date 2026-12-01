"""LeetCode 378. Kth Smallest Element in a Sorted Matrix (Medium)
Approach: Binary search on the value: count how many entries are <= mid by walking from the
bottom-left corner (O(n) per count); the smallest value with count >= k is the answer.
Time O(n log(max - min)), space O(1).
"""


class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n = len(matrix)

        def count_at_most(x: int) -> int:
            r, c, count = n - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= x:
                    count += r + 1
                    c += 1
                else:
                    r -= 1
            return count

        lo, hi = matrix[0][0], matrix[-1][-1]
        while lo < hi:
            mid = (lo + hi) // 2
            if count_at_most(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    s = Solution()
    m = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    assert s.kthSmallest(m, 8) == 13
    assert [s.kthSmallest(m, k) for k in range(1, 10)] == sorted(v for row in m for v in row)
    assert s.kthSmallest([[-5]], 1) == -5
    print("lc378 ok")
