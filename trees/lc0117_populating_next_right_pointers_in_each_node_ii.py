"""LeetCode 117. Populating Next Right Pointers in Each Node II (Medium)
Approach: The tree may not be perfect. Walk each level through its next pointers and build the
level below as a linked list with a dummy head and a tail pointer; then move down to it.
Time O(n), space O(1).
"""
from typing import Optional


class Node:
    def __init__(self, val: int = 0, left=None, right=None, next=None):
        self.val, self.left, self.right, self.next = val, left, right, next


class Solution:
    def connect(self, root: "Optional[Node]") -> "Optional[Node]":
        level = root
        while level:
            dummy = tail = Node(0)
            node = level
            while node:
                for child in (node.left, node.right):
                    if child:
                        tail.next = tail = child
                node = node.next
            level = dummy.next
        return root


# ---- helpers for local testing ----
def build(vals):
    if not vals:
        return None
    nodes = [Node(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


def serialize(root):
    out, level = [], root
    while level:
        node = level
        while node:
            out.append(node.val)
            node = node.next
        out.append("#")
        # find the leftmost node of the next level
        node, level = level, None
        while node and not level:
            level = node.left or node.right
            node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    assert serialize(s.connect(build([1, 2, 3, 4, 5, None, 7]))) == [1, "#", 2, 3, "#", 4, 5, 7, "#"]
    assert s.connect(None) is None
    assert serialize(s.connect(build([1, 2, None, 3]))) == [1, "#", 2, "#", 3, "#"]
    print("lc117 ok")
