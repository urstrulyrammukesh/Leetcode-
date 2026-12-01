"""LeetCode 237. Delete Node in a Linked List (Medium)
Approach: We can't reach the node before it, so copy the next node's value into this node and
unlink the next node instead.
Time O(1), space O(1).
"""


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def deleteNode(self, node: ListNode) -> None:
        node.val = node.next.val
        node.next = node.next.next


# ---- helpers for local testing ----
def build(vals):
    dummy = tail = ListNode(0)
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    head = build([4, 5, 1, 9])
    s.deleteNode(head.next)
    assert to_list(head) == [4, 1, 9]
    head = build([4, 5, 1, 9])
    s.deleteNode(head.next.next)
    assert to_list(head) == [4, 5, 9]
    print("lc237 ok")
