"""LeetCode 109. Convert Sorted List to Binary Search Tree (Medium)
Approach: Count the nodes, then build the tree in inorder: build the left half, take the current
list node as the root, move the list on, build the right half. Each list node is read once.
Time O(n), space O(log n).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        size, node = 0, head
        while node:
            size += 1
            node = node.next
        current = head

        def build(lo: int, hi: int) -> Optional[TreeNode]:
            nonlocal current
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            left = build(lo, mid - 1)
            root = TreeNode(current.val, left)
            current = current.next
            root.right = build(mid + 1, hi)
            return root

        return build(0, size - 1)


# ---- helpers for local testing ----
def make_list(vals):
    dummy = tail = ListNode()
    for v in vals:
        tail.next = tail = ListNode(v)
    return dummy.next


def inorder(node):
    return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)


def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


def balanced(node):
    return node is None or (abs(height(node.left) - height(node.right)) <= 1 and balanced(node.left) and balanced(node.right))


if __name__ == "__main__":
    s = Solution()
    root = s.sortedListToBST(make_list([-10, -3, 0, 5, 9]))
    assert inorder(root) == [-10, -3, 0, 5, 9] and balanced(root)
    assert s.sortedListToBST(make_list([])) is None
    root = s.sortedListToBST(make_list(list(range(100))))
    assert inorder(root) == list(range(100)) and balanced(root)
    print("lc109 ok")
