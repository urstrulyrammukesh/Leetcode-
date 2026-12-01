"""LeetCode 2940. Find Building Where Alice and Bob Can Meet (Hard)
Approach: Answer easy queries directly; for the rest, sweep from the right with a monotonic stack and binary search the first taller building
Time O((n + q) log n), space O(n + q).
"""


class Solution:
    def leftmostBuildingQueries(self, heights: list[int], queries: list[list[int]]) -> list[int]:
        res = [-1] * len(queries)
        pending = [[] for _ in heights]
        for i, (a, b) in enumerate(queries):
            if a > b:
                a, b = b, a
            if a == b or heights[a] < heights[b]:
                res[i] = b
            else:
                pending[b].append((heights[a], i))
        stack = []
        for j in range(len(heights) - 1, -1, -1):
            for h, i in pending[j]:
                if not stack or heights[stack[0]] <= h:
                    continue
                lo, hi = 0, len(stack) - 1
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if heights[stack[mid]] > h:
                        lo = mid
                    else:
                        hi = mid - 1
                res[i] = stack[lo]
            while stack and heights[stack[-1]] <= heights[j]:
                stack.pop()
            stack.append(j)
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.leftmostBuildingQueries([6, 4, 8, 5, 2, 7], [[0, 1], [0, 3], [2, 4], [3, 4], [2, 2]]) == [2, 5, -1, 5, 2]
    assert s.leftmostBuildingQueries([5, 3, 8, 2, 6, 1, 4, 6], [[0, 7], [3, 5], [5, 2], [3, 0], [1, 6]]) == [7, 6, -1, 4, 6]
    print("lc2940 ok")
