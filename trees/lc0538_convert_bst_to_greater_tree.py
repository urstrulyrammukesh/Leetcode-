"""LeetCode 538. Convert BST to Greater Tree (Medium)
Approach: Reverse in-order walk (right, node, left) with a running sum written into each node
Time O(n), space O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        running, stack, node = 0, [], root
        while stack or node:
            while node:
                stack.append(node)
                node = node.right
            node = stack.pop()
            running += node.val
            node.val = running
            node = node.left
        return root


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


def to_list(root):
    out, queue, i = [], [root], 0
    while i < len(queue):
        node = queue[i]
        i += 1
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
    root = build([4, 1, 6, 0, 2, 5, 7, None, None, None, 3, None, None, None, 8])
    assert to_list(s.convertBST(root)) == [30, 36, 21, 36, 35, 26, 15, None, None, None, 33, None, None, None, 8]
    assert to_list(s.convertBST(build([0, None, 1]))) == [1, None, 1]
    print("lc538 ok")
