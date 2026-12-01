"""LeetCode 455. Assign Cookies (Easy)
Approach: Sort both; give each cookie (smallest first) to the least greedy child it can satisfy
Time O(n log n), space O(1) besides sorting.
"""


class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g, s = sorted(g), sorted(s)
        child = 0
        for size in s:
            if child < len(g) and size >= g[child]:
                child += 1
        return child


if __name__ == "__main__":
    s = Solution()
    assert s.findContentChildren([1, 2, 3], [1, 1]) == 1
    assert s.findContentChildren([1, 2], [1, 2, 3]) == 2
    print("lc455 ok")
