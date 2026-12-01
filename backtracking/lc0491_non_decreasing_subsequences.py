"""LeetCode 491. Non-decreasing Subsequences (Medium)
Approach: Backtrack over start indexes; a set per level skips a value already tried at that position
Time O(n * 2^n), space O(n).
"""


class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        out, path = [], []

        def dfs(start: int) -> None:
            if len(path) >= 2:
                out.append(path[:])
            used = set()
            for i in range(start, len(nums)):
                if nums[i] in used or (path and nums[i] < path[-1]):
                    continue
                used.add(nums[i])
                path.append(nums[i])
                dfs(i + 1)
                path.pop()

        dfs(0)
        return out


if __name__ == "__main__":
    s = Solution()
    expected = [[4, 6], [4, 6, 7], [4, 6, 7, 7], [4, 7], [4, 7, 7], [6, 7], [6, 7, 7], [7, 7]]
    assert sorted(s.findSubsequences([4, 6, 7, 7])) == expected
    assert s.findSubsequences([4, 4, 3, 2, 1]) == [[4, 4]]
    print("lc491 ok")
