"""LeetCode 2196. Create Binary Tree From Descriptions (Medium)
Approach: Create every node in a map and link the children; the root is the only parent that is never a child
Time O(n), space O(n).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def createBinaryTree(self, descriptions: list[list[int]]):
        nodes, children = {}, set()
        for p, c, left in descriptions:
            if p not in nodes:
                nodes[p] = TreeNode(p)
            if c not in nodes:
                nodes[c] = TreeNode(c)
            if left:
                nodes[p].left = nodes[c]
            else:
                nodes[p].right = nodes[c]
            children.add(c)
        for p, _, _ in descriptions:
            if p not in children:
                return nodes[p]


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
    desc = [[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]
    assert to_list(s.createBinaryTree(desc)) == [50, 20, 80, 15, 17, 19]
    assert to_list(s.createBinaryTree([[1, 2, 1], [2, 3, 0], [3, 4, 1]])) == [1, 2, None, None, 3, 4]
    print("lc2196 ok")
