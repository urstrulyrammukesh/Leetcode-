"""LeetCode 1929. Concatenation of Array (Easy)
Approach: The answer is nums followed by nums again
Time O(n), space O(n).
"""


class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        return nums + nums


if __name__ == "__main__":
    s = Solution()
    assert s.getConcatenation([1, 2, 1]) == [1, 2, 1, 1, 2, 1]
    assert s.getConcatenation([1, 3, 2, 1]) == [1, 3, 2, 1, 1, 3, 2, 1]
    print("lc1929 ok")
