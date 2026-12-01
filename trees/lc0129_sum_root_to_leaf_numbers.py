"""LeetCode 129. Sum Root to Leaf Numbers (Medium)
Approach: DFS carrying the number built so far (number * 10 + node value); add it to the total
at every leaf.
Time O(n), space O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        total = 0
        stack = [(root, 0)] if root else []
        while stack:
            node, number = stack.pop()
            number = number * 10 + node.val
            if not node.left and not node.right:
                total += number
            if node.left:
                stack.append((node.left, number))
            if node.right:
                stack.append((node.right, number))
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
    assert s.sumNumbers(build([1, 2, 3])) == 25
    assert s.sumNumbers(build([4, 9, 0, 5, 1])) == 1026
    assert s.sumNumbers(build([0])) == 0
    assert s.sumNumbers(build([1, 0])) == 10
    print("lc129 ok")
