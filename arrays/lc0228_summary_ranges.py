"""LeetCode 228. Summary Ranges (Easy)
Approach: Walk the sorted list and extend the current run while the next number is one bigger;
write "a->b" for a run, or just "a" when it is a single number.
Time O(n), space O(1) besides the output.
"""


class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        out = []
        i = 0
        while i < len(nums):
            j = i
            while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                j += 1
            out.append(str(nums[i]) if i == j else f"{nums[i]}->{nums[j]}")
            i = j + 1
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.summaryRanges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
    assert s.summaryRanges([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"]
    assert s.summaryRanges([]) == []
    assert s.summaryRanges([-1]) == ["-1"]
    print("lc228 ok")
