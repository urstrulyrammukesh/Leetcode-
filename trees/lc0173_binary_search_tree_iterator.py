"""LeetCode 173. Binary Search Tree Iterator (Medium)
Approach: A controlled inorder walk: keep a stack of the leftmost path. next() pops the top and
pushes the left path of its right child. Each node is pushed and popped once.
Time O(1) amortised per call, space O(height).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self._push_left(root)

    def _push_left(self, node: Optional[TreeNode]) -> None:
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val

    def hasNext(self) -> bool:
        return bool(self.stack)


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
    it = BSTIterator(build([7, 3, 15, None, None, 9, 20]))
    out = []
    while it.hasNext():
        out.append(it.next())
    assert out == [3, 7, 9, 15, 20]
    it = BSTIterator(build([1]))
    assert it.hasNext() and it.next() == 1 and not it.hasNext()
    print("lc173 ok")
