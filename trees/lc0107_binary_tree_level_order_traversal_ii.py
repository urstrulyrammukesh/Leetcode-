"""LeetCode 107. Binary Tree Level Order Traversal II (Medium)
Approach: Normal BFS level by level, then reverse the list of levels (bottom level first).
Time O(n), space O(n).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def levelOrderBottom(self, root: Optional[TreeNode]) -> list[list[int]]:
        if not root:
            return []
        levels, queue = [], deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            levels.append(level)
        return levels[::-1]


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
    assert s.levelOrderBottom(build([3, 9, 20, None, None, 15, 7])) == [[15, 7], [9, 20], [3]]
    assert s.levelOrderBottom(build([1])) == [[1]]
    assert s.levelOrderBottom(build([])) == []
    print("lc107 ok")
