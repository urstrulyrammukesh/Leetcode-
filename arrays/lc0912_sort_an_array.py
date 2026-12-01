"""LeetCode 912. Sort an Array (Medium)
Approach: Bottom-up merge sort: merge runs of width 1, 2, 4, ... without built-in sorting
Time O(n log n), space O(n).
"""


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        src, width = nums[:], 1
        while width < n:
            dst = []
            for lo in range(0, n, 2 * width):
                a = src[lo:lo + width]
                b = src[lo + width:lo + 2 * width]
                i = j = 0
                while i < len(a) and j < len(b):
                    if a[i] <= b[j]:
                        dst.append(a[i])
                        i += 1
                    else:
                        dst.append(b[j])
                        j += 1
                dst.extend(a[i:])
                dst.extend(b[j:])
            src = dst
            width *= 2
        return src


if __name__ == "__main__":
    s = Solution()
    assert s.sortArray([5, 2, 3, 1]) == [1, 2, 3, 5]
    assert s.sortArray([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]
    print("lc912 ok")
