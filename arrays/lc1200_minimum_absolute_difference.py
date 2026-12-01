"""LeetCode 1200. Minimum Absolute Difference (Easy)
Approach: Sort; the smallest gap is between neighbours, then list every neighbour pair with that gap
Time O(n log n), space O(n).
"""


class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr = sorted(arr)
        best = min(b - a for a, b in zip(arr, arr[1:]))
        return [[a, b] for a, b in zip(arr, arr[1:]) if b - a == best]


if __name__ == "__main__":
    s = Solution()
    assert s.minimumAbsDifference([4, 2, 1, 3]) == [[1, 2], [2, 3], [3, 4]]
    assert s.minimumAbsDifference([1, 3, 6, 10, 15]) == [[1, 3]]
    print("lc1200 ok")
