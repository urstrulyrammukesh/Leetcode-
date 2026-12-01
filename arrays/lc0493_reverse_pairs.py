"""LeetCode 493. Reverse Pairs (Hard)
Approach: Merge sort: before merging two sorted halves, count pairs left > 2 * right with a moving pointer
Time O(n log^2 n), space O(n).
"""


class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def sort(arr):
            if len(arr) <= 1:
                return arr, 0
            mid = len(arr) // 2
            left, a = sort(arr[:mid])
            right, b = sort(arr[mid:])
            count, j = a + b, 0
            for x in left:
                while j < len(right) and x > 2 * right[j]:
                    j += 1
                count += j
            return sorted(left + right), count

        return sort(nums)[1]


if __name__ == "__main__":
    s = Solution()
    assert s.reversePairs([1, 3, 2, 3, 1]) == 2
    assert s.reversePairs([2, 4, 3, 5, 1]) == 3
    print("lc493 ok")
