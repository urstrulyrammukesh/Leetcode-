"""LeetCode 434. Number of Segments in a String (Easy)
Approach: split() with no argument drops every run of spaces, so the number of pieces is the answer
Time O(n), space O(n).
"""


class Solution:
    def countSegments(self, s: str) -> int:
        return len(s.split())


if __name__ == "__main__":
    s = Solution()
    assert s.countSegments("Hello, my name is John") == 5
    assert s.countSegments("Hello") == 1
    assert s.countSegments("") == 0
    print("lc434 ok")
