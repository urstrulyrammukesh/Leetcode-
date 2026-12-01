"""LeetCode 701. Insert into a Binary Search Tree (Medium)
Approach: Walk down the BST comparing with each node and hang the new node on the first empty child
Time O(h), space O(1).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def insertIntoBST(self, root, val: int):
        new = TreeNode(val)
        if not root:
            return new
        node = root
        while True:
            if val < node.val:
                if node.left:
                    node = node.left
                else:
                    node.left = new
                    break
            else:
                if node.right:
                    node = node.right
                else:
                    node.right = new
                    break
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
    assert to_list(s.insertIntoBST(build([4, 2, 7, 1, 3]), 5)) == [4, 2, 7, 1, 3, 5]
    assert to_list(s.insertIntoBST(None, 5)) == [5]
    print("lc701 ok")
