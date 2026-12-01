"""LeetCode 315. Count of Smaller Numbers After Self (Hard)
Approach: Walk from the right and keep a Fenwick tree of values seen; count how many seen values are smaller
Time O(n log V), space O(V).
"""


class Solution:
    def countSmaller(self, nums: list[int]) -> list[int]:
        offset = 10**4 + 1
        size = 2 * 10**4 + 2
        tree = [0] * (size + 1)
        out = []
        for x in reversed(nums):
            i = x + offset
            total, j = 0, i - 1
            while j:
                total += tree[j]
                j -= j & -j
            out.append(total)
            while i <= size:
                tree[i] += 1
                i += i & -i
        return out[::-1]


if __name__ == "__main__":
    s = Solution()
    assert s.countSmaller([5, 2, 6, 1]) == [2, 1, 1, 0]
    assert s.countSmaller([-1]) == [0]
    assert s.countSmaller([-1, -1]) == [0, 0]
    print("lc315 ok")
