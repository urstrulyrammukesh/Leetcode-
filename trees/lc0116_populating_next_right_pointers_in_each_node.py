"""LeetCode 116. Populating Next Right Pointers in Each Node (Medium)
Approach: The tree is perfect, so use the next pointers already set on one level to walk it
like a linked list while linking the level below: left.next = right, and
right.next = node.next.left.
Time O(n), space O(1).
"""
from typing import Optional


class Node:
    def __init__(self, val: int = 0, left=None, right=None, next=None):
        self.val, self.left, self.right, self.next = val, left, right, next


class Solution:
    def connect(self, root: "Optional[Node]") -> "Optional[Node]":
        leftmost = root
        while leftmost and leftmost.left:
            node = leftmost
            while node:
                node.left.next = node.right
                if node.next:
                    node.right.next = node.next.left
                node = node.next
            leftmost = leftmost.left
        return root


# ---- helpers for local testing ----
def perfect(vals):
    nodes = [Node(v) for v in vals]
    for i, node in enumerate(nodes):
        if 2 * i + 2 < len(nodes):
            node.left, node.right = nodes[2 * i + 1], nodes[2 * i + 2]
    return nodes[0] if nodes else None


def serialize(root):
    """LeetCode's output form: each level left to right via next, then '#'."""
    out, level = [], root
    while level:
        node = level
        while node:
            out.append(node.val)
            node = node.next
        out.append("#")
        level = level.left
    return out


if __name__ == "__main__":
    s = Solution()
    assert serialize(s.connect(perfect([1, 2, 3, 4, 5, 6, 7]))) == [1, "#", 2, 3, "#", 4, 5, 6, 7, "#"]
    assert s.connect(None) is None
    assert serialize(s.connect(perfect([1]))) == [1, "#"]
    print("lc116 ok")
