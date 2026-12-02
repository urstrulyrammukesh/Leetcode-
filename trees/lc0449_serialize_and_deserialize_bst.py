"""LeetCode 449. Serialize and Deserialize BST (Medium)
Approach: Store only the preorder values (a BST is fixed by its preorder); rebuild with a stack: smaller goes left, otherwise pop to find the parent for the right child
Time O(n), space O(n). Iterative, so deep trees cannot overflow the call stack.
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Codec:
    def serialize(self, root) -> str:
        out, st = [], [root] if root else []
        while st:
            n = st.pop()
            out.append(str(n.val))
            if n.right:
                st.append(n.right)
            if n.left:
                st.append(n.left)
        return " ".join(out)

    def deserialize(self, data: str):
        if not data:
            return None
        vals = list(map(int, data.split()))
        root = TreeNode(vals[0])
        st = [root]
        for v in vals[1:]:
            node = TreeNode(v)
            if v < st[-1].val:
                st[-1].left = node
            else:
                parent = None
                while st and st[-1].val < v:
                    parent = st.pop()
                parent.right = node
            st.append(node)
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
    c = Codec()
    for vals in ([2, 1, 3], [], [5, 3, 6, 2, 4, None, 7], [1, None, 2, None, 3]):
        assert to_list(c.deserialize(c.serialize(build(vals)))) == vals
    print("lc449 ok")
