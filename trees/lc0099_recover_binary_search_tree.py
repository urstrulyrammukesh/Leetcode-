"""LeetCode 99. Recover Binary Search Tree (Medium)
Approach: An inorder walk of a BST is sorted. With two nodes swapped, the walk has one or two
places where a value is smaller than the one before; the first bad "previous" and the last bad
"current" are the swapped nodes. Swap their values back.
Time O(n), space O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        first = second = prev = None
        stack, node = [], root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            if prev and prev.val > node.val:
                if first is None:
                    first = prev
                second = node
            prev = node
            node = node.right
        first.val, second.val = second.val, first.val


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


def inorder(node):
    return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)


if __name__ == "__main__":
    s = Solution()
    root = build([1, 3, None, None, 2])
    s.recoverTree(root)
    assert inorder(root) == [1, 2, 3]
    root = build([3, 1, 4, None, None, 2])
    s.recoverTree(root)
    assert inorder(root) == [1, 2, 3, 4]
    root = build([2, 3, 1])
    s.recoverTree(root)
    assert inorder(root) == [1, 2, 3]
    print("lc99 ok")
