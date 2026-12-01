"""LeetCode 404. Sum of Left Leaves (Easy)
Approach: Walk the tree with a stack, remembering whether each node is a left child; add the
value of every left child that is a leaf.
Time O(n), space O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        total = 0
        stack = [(root, False)] if root else []
        while stack:
            node, is_left = stack.pop()
            if is_left and not node.left and not node.right:
                total += node.val
            if node.left:
                stack.append((node.left, True))
            if node.right:
                stack.append((node.right, False))
        return total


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
    assert s.sumOfLeftLeaves(build([3, 9, 20, None, None, 15, 7])) == 24
    assert s.sumOfLeftLeaves(build([1])) == 0
    assert s.sumOfLeftLeaves(build([1, 2, 3, 4, 5])) == 4
    print("lc404 ok")
