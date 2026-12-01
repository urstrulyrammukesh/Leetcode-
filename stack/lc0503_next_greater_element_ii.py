"""LeetCode 503. Next Greater Element II (Medium)
Approach: Monotonic stack of indexes, walking the array twice so the search wraps around
Time O(n), space O(n).
"""


class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        out, stack = [-1] * n, []
        for i in range(2 * n):
            x = nums[i % n]
            while stack and nums[stack[-1]] < x:
                out[stack.pop()] = x
            if i < n:
                stack.append(i)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.nextGreaterElements([1, 2, 1]) == [2, -1, 2]
    assert s.nextGreaterElements([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    print("lc503 ok")
