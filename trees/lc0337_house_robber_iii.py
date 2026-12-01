"""LeetCode 337. House Robber III (Medium)
Approach: Post-order: each node returns (best if robbed, best if skipped); robbing a node means skipping both children
Time O(n), space O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        best = {None: (0, 0)}
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if not node:
                continue
            if done:
                l, r = best[node.left], best[node.right]
                best[node] = (node.val + l[1] + r[1], max(l) + max(r))
            else:
                stack += [(node, True), (node.right, False), (node.left, False)]
        return max(best[root])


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
    assert s.rob(build([3, 2, 3, None, 3, None, 1])) == 7
    assert s.rob(build([3, 4, 5, 1, 3, None, 1])) == 9
    assert s.rob(None) == 0
    print("lc337 ok")
