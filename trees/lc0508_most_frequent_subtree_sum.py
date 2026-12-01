"""LeetCode 508. Most Frequent Subtree Sum (Medium)
Approach: Post-order sums (iterative) counted in a Counter; return every sum with the top count
Time O(n), space O(n).
"""
from collections import Counter
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> list[int]:
        sums = {None: 0}
        counts = Counter()
        stack = [(root, False)]
        while stack:
            node, done = stack.pop()
            if not node:
                continue
            if done:
                sums[node] = node.val + sums[node.left] + sums[node.right]
                counts[sums[node]] += 1
            else:
                stack += [(node, True), (node.right, False), (node.left, False)]
        best = max(counts.values())
        return [v for v, c in counts.items() if c == best]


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
    assert sorted(s.findFrequentTreeSum(build([5, 2, -3]))) == [-3, 2, 4]
    assert s.findFrequentTreeSum(build([5, 2, -5])) == [2]
    print("lc508 ok")
