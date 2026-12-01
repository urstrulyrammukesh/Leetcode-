"""LeetCode 450. Delete Node in a BST (Medium)
Approach: Search down by value. To delete a node with one child, return that child; with two
children, copy in the smallest value of the right subtree and delete that value from the right.
Time O(height), space O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            succ = root.right
            while succ.left:
                succ = succ.left
            root.val = succ.val
            root.right = self.deleteNode(root.right, succ.val)
        return root


# ---- helpers for local testing ----
def insert(root, v):
    if not root:
        return TreeNode(v)
    if v < root.val:
        root.left = insert(root.left, v)
    else:
        root.right = insert(root.right, v)
    return root


def inorder(node):
    return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)


if __name__ == "__main__":
    s = Solution()
    for key in [5, 3, 6, 2, 4, 7, 0]:
        root = None
        for v in [5, 3, 6, 2, 4, 7]:
            root = insert(root, v)
        root = s.deleteNode(root, key)
        assert inorder(root) == [v for v in [2, 3, 4, 5, 6, 7] if v != key]
    assert s.deleteNode(None, 0) is None
    print("lc450 ok")
