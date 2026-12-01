"""LeetCode 687. Longest Univalue Path (Medium)
Approach: Post-order: each node returns the longest same-value arm going down; the best path joins the left and right arms
Time O(n), space O(n).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def longestUnivaluePath(self, root) -> int:
        best, down = 0, {None: 0}
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if not node:
                continue
            if done:
                l = down[node.left] + 1 if node.left and node.left.val == node.val else 0
                r = down[node.right] + 1 if node.right and node.right.val == node.val else 0
                best = max(best, l + r)
                down[node] = max(l, r)
            else:
                stack += [(node, True), (node.right, False), (node.left, False)]
        return best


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
    assert s.longestUnivaluePath(build([5, 4, 5, 1, 1, None, 5])) == 2
    assert s.longestUnivaluePath(build([1, 4, 5, 4, 4, None, 5])) == 2
    assert s.longestUnivaluePath(None) == 0
    print("lc687 ok")
