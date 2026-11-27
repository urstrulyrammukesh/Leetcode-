"""LeetCode 287. Find the Duplicate Number (Medium)
Approach: Treat i -> nums[i] as a linked list. The duplicate is where the cycle starts,
so use Floyd's tortoise and hare (no extra memory, array not modified).
Hinglish: index ko "next pointer" maano; do value same index par point karti hain to cycle banta hai, aur cycle ka start hi duplicate hai.
Time O(n), space O(1).
"""


class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow


if __name__ == "__main__":
    s = Solution()
    assert s.findDuplicate([1, 3, 4, 2, 2]) == 2
    assert s.findDuplicate([3, 1, 3, 4, 2]) == 3
    assert s.findDuplicate([3, 3, 3, 3, 3]) == 3
    assert s.findDuplicate([1, 1]) == 1
    assert s.findDuplicate([2, 5, 9, 6, 9, 3, 8, 9, 7, 1]) == 9
    print("lc287 ok")
