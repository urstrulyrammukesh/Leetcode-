"""LeetCode 114. Flatten Binary Tree to Linked List (Medium)
Approach: Morris-style. For each node with a left child, find the rightmost node of the
left subtree, hang the right subtree there, move left to right, then continue right.
Hinglish: left subtree ko right ki jagah le aao, aur purana right uske sabse aakhri node ke neeche jod do.
Time O(n), space O(1).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        node = root
        while node:
            if node.left:
                tail = node.left
                while tail.right:
                    tail = tail.right
                tail.right = node.right
                node.right, node.left = node.left, None
            node = node.right


# ---- helpers for local testing (LeetCode gives you TreeNode) ----
def build(vals):
    """Build a tree from LeetCode level-order form, e.g. [1, None, 2]."""
    if not vals or vals[0] is None:
        return None
    it = iter(vals)
    root = TreeNode(next(it))
    queue = deque([root])
    while queue:
        node = queue.popleft()
        for side in ("left", "right"):
            v = next(it, "end")
            if v == "end":
                return root
            if v is not None:
                child = TreeNode(v)
                setattr(node, side, child)
                queue.append(child)
    return root


if __name__ == "__main__":
    s = Solution()
    for vals, want in (([1, 2, 5, 3, 4, None, 6], [1, 2, 3, 4, 5, 6]), ([], []), ([0], [0]),
                       ([1, None, 2, 3], [1, 2, 3])):
        root = build(vals)
        s.flatten(root)
        got, node = [], root
        while node:
            assert node.left is None
            got.append(node.val)
            node = node.right
        assert got == want, (got, want)
    print("lc114 ok")
