"""LeetCode 513. Find Bottom Left Tree Value (Medium)
Approach: BFS that visits right children before left ones; the very last node visited is the
leftmost node of the bottom level.
Time O(n), space O(width).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        queue = deque([root])
        node = root
        while queue:
            node = queue.popleft()
            if node.right:
                queue.append(node.right)
            if node.left:
                queue.append(node.left)
        return node.val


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
    assert s.findBottomLeftValue(build([2, 1, 3])) == 1
    assert s.findBottomLeftValue(build([1, 2, 3, 4, None, 5, 6, None, None, 7])) == 7
    assert s.findBottomLeftValue(build([0])) == 0
    print("lc513 ok")
