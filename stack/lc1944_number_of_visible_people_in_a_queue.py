"""LeetCode 1944. Number of Visible People in a Queue (Hard)
Approach: Scan from the right with a decreasing stack: everyone shorter you pop is visible, plus the first taller one left on the stack
Time O(n), space O(n).
"""


class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        ans = [0] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and stack[-1] < heights[i]:
                stack.pop()
                ans[i] += 1
            if stack:
                ans[i] += 1
            stack.append(heights[i])
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.canSeePersonsCount([10, 6, 8, 5, 11, 9]) == [3, 1, 2, 1, 1, 0]
    assert s.canSeePersonsCount([5, 1, 2, 3, 10]) == [4, 1, 1, 1, 0]
    print("lc1944 ok")
