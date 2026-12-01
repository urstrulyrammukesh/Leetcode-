"""LeetCode 1700. Number of Students Unable to Eat Lunch (Easy)
Approach: Order in the queue does not matter: count wanted sandwich types and stop at the first top sandwich nobody wants
Time O(n), space O(1).
"""


class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        want = [students.count(0), students.count(1)]
        for i, s in enumerate(sandwiches):
            if want[s] == 0:
                return len(sandwiches) - i
            want[s] -= 1
        return 0


if __name__ == "__main__":
    s = Solution()
    assert s.countStudents([1, 1, 0, 0], [0, 1, 0, 1]) == 0
    assert s.countStudents([1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]) == 3
    print("lc1700 ok")
