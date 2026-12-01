"""LeetCode 95. Unique Binary Search Trees II (Medium)
Approach: For a range lo..hi, try every value as the root; every left tree from lo..root-1
pairs with every right tree from root+1..hi. Memoise by range (subtrees can be shared).
Time and space O(Catalan(n) * n).
"""
from functools import lru_cache
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def generateTrees(self, n: int) -> list[Optional[TreeNode]]:
        @lru_cache(maxsize=None)
        def build(lo: int, hi: int) -> list:
            if lo > hi:
                return [None]
            trees = []
            for root in range(lo, hi + 1):
                for left in build(lo, root - 1):
                    for right in build(root + 1, hi):
                        trees.append(TreeNode(root, left, right))
            return trees

        return build(1, n)


# ---- helpers for local testing ----
def preorder(node):
    return [] if node is None else [node.val] + preorder(node.left) + preorder(node.right)


def inorder(node):
    return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)


if __name__ == "__main__":
    s = Solution()
    trees = s.generateTrees(3)
    assert len(trees) == 5
    assert all(inorder(t) == [1, 2, 3] for t in trees)
    assert len({tuple(preorder(t)) for t in trees}) == 5
    assert len(s.generateTrees(1)) == 1
    assert len(s.generateTrees(5)) == 42
    print("lc95 ok")
