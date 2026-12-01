"""LeetCode 106. Construct Binary Tree from Inorder and Postorder Traversal (Medium)
Approach: The last value of postorder is the root. Its position in inorder splits the left and
right subtrees. Take roots from the end of postorder and build the right subtree first.
Time O(n) with a value -> inorder index map, space O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> Optional[TreeNode]:
        where = {v: i for i, v in enumerate(inorder)}
        post = postorder[:]

        def build(lo: int, hi: int) -> Optional[TreeNode]:
            if lo > hi:
                return None
            root = TreeNode(post.pop())
            mid = where[root.val]
            root.right = build(mid + 1, hi)
            root.left = build(lo, mid - 1)
            return root

        return build(0, len(inorder) - 1)


# ---- helpers for local testing ----
def level_order(root):
    """Return the tree in LeetCode level-order form, e.g. [3, 9, 20, None, None, 15, 7]."""
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node:
            out.append(node.val)
            queue += [node.left, node.right]
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    s = Solution()
    assert level_order(s.buildTree([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])) == [3, 9, 20, None, None, 15, 7]
    assert level_order(s.buildTree([-1], [-1])) == [-1]
    assert level_order(s.buildTree([1, 2], [2, 1])) == [1, None, 2]
    assert level_order(s.buildTree([2, 1], [2, 1])) == [1, 2]
    print("lc106 ok")
