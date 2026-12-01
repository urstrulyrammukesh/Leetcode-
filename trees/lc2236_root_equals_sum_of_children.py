"""LeetCode 2236. Root Equals Sum of Children (Easy)
Approach: The tree has exactly three nodes, so compare root.val with the two children directly
Time O(1), space O(1).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def checkTree(self, root) -> bool:
        return root.val == root.left.val + root.right.val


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
    assert s.checkTree(build([10, 4, 6]))
    assert not s.checkTree(build([5, 3, 1]))
    print("lc2236 ok")
