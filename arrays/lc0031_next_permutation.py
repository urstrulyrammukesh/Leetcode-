"""LeetCode 31. Next Permutation (Medium)
Approach: From the right, find the first i with nums[i] < nums[i+1]. Swap nums[i] with the
smallest bigger value to its right, then reverse the tail (it was descending).
Hinglish: right se pehla "dip" dhoondo, usse thoda bada number swap karo, phir baaki tail ulta kar do.
Time O(n), space O(1).
"""


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])


if __name__ == "__main__":
    s = Solution()
    for a, want in (([1, 2, 3], [1, 3, 2]), ([3, 2, 1], [1, 2, 3]), ([1, 1, 5], [1, 5, 1]),
                    ([1, 3, 2], [2, 1, 3]), ([2, 3, 1], [3, 1, 2]), ([1], [1])):
        s.nextPermutation(a)
        assert a == want, (a, want)
    print("lc31 ok")
