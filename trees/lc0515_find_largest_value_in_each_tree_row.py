"""LeetCode 515. Find Largest Value in Each Tree Row (Medium)
Approach: Level-order BFS; record the max of each level
Time O(n), space O(width).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> list[int]:
        out, level = [], [root] if root else []
        while level:
            out.append(max(node.val for node in level))
            level = [kid for node in level for kid in (node.left, node.right) if kid]
        return out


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
    assert s.largestValues(build([1, 3, 2, 5, 3, None, 9])) == [1, 3, 9]
    assert s.largestValues(build([1, 2, 3])) == [1, 3]
    assert s.largestValues(None) == []
    print("lc515 ok")
