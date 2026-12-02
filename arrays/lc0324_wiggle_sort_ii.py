"""LeetCode 324. Wiggle Sort II (Medium)
Approach: Sort, then put the smaller half (reversed) on even indexes and the larger half (reversed) on odd ones so equal values never touch
Time O(n log n), space O(n).
"""


class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        a = sorted(nums)
        half = (len(a) + 1) // 2
        nums[::2] = a[:half][::-1]
        nums[1::2] = a[half:][::-1]


if __name__ == "__main__":
    s = Solution()
    for case in ([1, 5, 1, 1, 6, 4], [1, 3, 2, 2, 3, 1], [4, 5, 5, 6], [1, 1, 2, 1, 2, 2, 1]):
        a = case[:]
        s.wiggleSort(a)
        assert sorted(a) == sorted(case)
        assert all((a[i] < a[i + 1]) if i % 2 == 0 else (a[i] > a[i + 1]) for i in range(len(a) - 1)), a
    print("lc324 ok")
