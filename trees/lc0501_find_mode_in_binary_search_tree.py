"""LeetCode 501. Find Mode in Binary Search Tree (Easy)
Approach: In-order walk visits equal values together; track the current run length and the best run
Time O(n), space O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def findMode(self, root: Optional[TreeNode]) -> list[int]:
        modes, best, prev, run = [], 0, None, 0
        stack, node = [], root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            run = run + 1 if node.val == prev else 1
            prev = node.val
            if run > best:
                best, modes = run, [node.val]
            elif run == best:
                modes.append(node.val)
            node = node.right
        return modes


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
    assert s.findMode(build([1, None, 2, 2])) == [2]
    assert s.findMode(build([0])) == [0]
    print("lc501 ok")
