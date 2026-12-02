"""LeetCode 1339. Maximum Product of Splitted Binary Tree (Medium)
Approach: Compute every subtree sum (iteratively, deep trees are fine); cutting above a subtree gives sum * (total - sum)
Time O(n), space O(n).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def maxProduct(self, root) -> int:
        order, stack = [], [root]
        while stack:
            node = stack.pop()
            order.append(node)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        sub = {}
        for node in reversed(order):
            sub[node] = node.val + (sub[node.left] if node.left else 0) + (sub[node.right] if node.right else 0)
        total = sub[root]
        best = max(s * (total - s) for s in sub.values())
        return best % (10 ** 9 + 7)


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
    assert s.maxProduct(build([1, 2, 3, 4, 5, 6])) == 110
    assert s.maxProduct(build([1, None, 2, 3, 4, None, None, 5, 6])) == 90
    print("lc1339 ok")
