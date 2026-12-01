"""LeetCode 796. Rotate String (Easy)
Approach: goal is a rotation of s exactly when it has the same length and appears inside s + s
Time O(n), space O(n).
"""


class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s) == len(goal) and goal in s + s


if __name__ == "__main__":
    s = Solution()
    assert s.rotateString("abcde", "cdeab")
    assert not s.rotateString("abcde", "abced")
    print("lc796 ok")
