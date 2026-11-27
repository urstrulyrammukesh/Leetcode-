"""LeetCode 662. Maximum Width of Binary Tree (Medium)
Approach: BFS with heap-style positions (left child 2p, right child 2p + 1).
Width of a level = last position - first position + 1. Re-base positions per level so they stay small.
Hinglish: har node ko ek number do jaise array wale heap mein; ek level ka width = aakhri number - pehla number + 1.
Time O(n), space O(width).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        best, level = 0, [(root, 0)]
        while level:
            first = level[0][1]
            best = max(best, level[-1][1] - first + 1)
            nxt = []
            for node, p in level:
                p -= first
                if node.left:
                    nxt.append((node.left, 2 * p))
                if node.right:
                    nxt.append((node.right, 2 * p + 1))
            level = nxt
        return best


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
    assert s.widthOfBinaryTree(build([1, 3, 2, 5, 3, None, 9])) == 4
    assert s.widthOfBinaryTree(build([1, 3, 2, 5, None, None, 9, 6, None, 7])) == 7
    assert s.widthOfBinaryTree(build([1, 3, 2, 5])) == 2
    assert s.widthOfBinaryTree(build([1])) == 1
    print("lc662 ok")
