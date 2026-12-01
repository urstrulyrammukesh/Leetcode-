"""LeetCode 179. Largest Number (Medium)
Approach: Sort the numbers as strings so that a comes before b when a + b > b + a; joining them
in that order gives the biggest number. If the first one is "0", every number is 0.
Time O(n log n * k) for k-digit numbers, space O(n).
"""
from functools import cmp_to_key


class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        words = [str(x) for x in nums]
        words.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))
        return "0" if words[0] == "0" else "".join(words)


if __name__ == "__main__":
    s = Solution()
    assert s.largestNumber([10, 2]) == "210"
    assert s.largestNumber([3, 30, 34, 5, 9]) == "9534330"
    assert s.largestNumber([0, 0]) == "0"
    assert s.largestNumber([432, 43243]) == "43243432"
    print("lc179 ok")
