"""LeetCode 456. 132 Pattern (Medium)
Approach: Walk from the right with a decreasing stack. When a bigger number (the "3") pops
smaller ones, the largest popped value is the best "2" so far: it sits to the right of a bigger
number. Any number further left that is smaller than that "2" is the "1".
Time O(n), space O(n).
"""


class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        stack = []
        two = float("-inf")
        for x in reversed(nums):
            if x < two:
                return True
            while stack and stack[-1] < x:
                two = stack.pop()
            stack.append(x)
        return False


if __name__ == "__main__":
    s = Solution()
    assert not s.find132pattern([1, 2, 3, 4])
    assert s.find132pattern([3, 1, 4, 2])
    assert s.find132pattern([-1, 3, 2, 0])
    assert not s.find132pattern([1, 0, 1, -4, -3])
    assert s.find132pattern([3, 5, 0, 3, 4])
    print("lc456 ok")
