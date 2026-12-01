"""LeetCode 145. Binary Tree Postorder Traversal (Easy)
Approach: Iterative: a root-right-left preorder with a stack, reversed, is left-right-root.
Time O(n), space O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> list[int]:
        out, stack = [], [root] if root else []
        while stack:
            node = stack.pop()
            out.append(node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return out[::-1]


# ---- helpers for local testing ----
def build(vals):
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    s = Solution()
    assert s.postorderTraversal(build([1, None, 2, 3])) == [3, 2, 1]
    assert s.postorderTraversal(build([1, 2, 3, 4, 5, None, 8, None, None, 6, 7, 9])) == [4, 6, 7, 5, 2, 9, 8, 3, 1]
    assert s.postorderTraversal(build([])) == []
    assert s.postorderTraversal(build([1])) == [1]
    print("lc145 ok")
