"""LeetCode 429. N-ary Tree Level Order Traversal (Medium)
Approach: BFS level by level: record the values of the current level, then the next level is all their children
Time O(n), space O(width).
"""


class Solution:
    def levelOrder(self, root):
        out, level = [], [root] if root else []
        while level:
            out.append([node.val for node in level])
            level = [c for node in level for c in (node.children or [])]
        return out


if __name__ == "__main__":
    s = Solution()
    class Node:
        def __init__(self, val=None, children=None):
            self.val, self.children = val, children
    root = Node(1, [Node(3, [Node(5), Node(6)]), Node(2), Node(4)])
    assert s.levelOrder(root) == [[1], [3, 2, 4], [5, 6]]
    assert s.levelOrder(None) == []
    print("lc429 ok")
