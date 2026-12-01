"""LeetCode 331. Verify Preorder Serialization of a Binary Tree (Medium)
Approach: Count open child slots: every node fills one slot, a real node opens two; slots must never run out early and end at zero
Time O(n), space O(1).
"""


class Solution:
    def isValidSerialization(self, preorder: str) -> bool:
        slots = 1
        for node in preorder.split(","):
            if slots == 0:
                return False
            slots += 1 if node != "#" else -1
        return slots == 0


if __name__ == "__main__":
    s = Solution()
    assert s.isValidSerialization("9,3,4,#,#,1,#,#,2,#,6,#,#")
    assert not s.isValidSerialization("1,#")
    assert not s.isValidSerialization("9,#,#,1")
    assert s.isValidSerialization("#")
    print("lc331 ok")
