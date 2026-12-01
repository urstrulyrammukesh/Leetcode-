"""LeetCode 645. Set Mismatch (Easy)
Approach: sum(nums) - sum(set) is the duplicate; 1..n sum minus sum(set) is the missing number
Time O(n), space O(n).
"""


class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n, unique = len(nums), sum(set(nums))
        return [sum(nums) - unique, n * (n + 1) // 2 - unique]


if __name__ == "__main__":
    s = Solution()
    assert s.findErrorNums([1, 2, 2, 4]) == [2, 3]
    assert s.findErrorNums([1, 1]) == [1, 2]
    print("lc645 ok")
