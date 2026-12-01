"""LeetCode 437. Path Sum III (Medium)
Approach: Prefix sums along the root-to-node path: a downward path ending here sums to target
when (current sum - target) appeared earlier on the path. Count prefix sums in a map; add on the
way down and remove on the way back up.
Time O(n), space O(height).
"""
from collections import defaultdict
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        seen = defaultdict(int)
        seen[0] = 1

        def dfs(node: Optional[TreeNode], running: int) -> int:
            if not node:
                return 0
            running += node.val
            count = seen[running - targetSum]
            seen[running] += 1
            count += dfs(node.left, running) + dfs(node.right, running)
            seen[running] -= 1
            return count

        return dfs(root, 0)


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


if __name__ == "__main__":
    s = Solution()
    assert s.pathSum(build([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1]), 8) == 3
    assert s.pathSum(build([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1]), 22) == 3
    assert s.pathSum(build([]), 0) == 0
    assert s.pathSum(build([1, -1, 1]), 0) == 1
    print("lc437 ok")
