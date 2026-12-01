"""LeetCode 368. Largest Divisible Subset (Medium)
Approach: Sort, then LIS-style DP where j can come before i if nums[i] % nums[j] == 0; walk back the parent links
Time O(n^2), space O(n).
"""


class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        nums = sorted(nums)
        n = len(nums)
        size, prev = [1] * n, [-1] * n
        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and size[j] + 1 > size[i]:
                    size[i], prev[i] = size[j] + 1, j
        i = max(range(n), key=size.__getitem__)
        out = []
        while i != -1:
            out.append(nums[i])
            i = prev[i]
        return out[::-1]


if __name__ == "__main__":
    s = Solution()
    res = s.largestDivisibleSubset([1, 2, 3])
    assert len(res) == 2 and res[1] % res[0] == 0
    assert s.largestDivisibleSubset([1, 2, 4, 8]) == [1, 2, 4, 8]
    print("lc368 ok")
