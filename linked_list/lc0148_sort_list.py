"""LeetCode 148. Sort List (Medium)
Approach: Merge sort on the list: split at the middle with slow/fast pointers,
sort both halves, merge them like Merge Two Sorted Lists.
Hinglish: linked list par merge sort best hai, kyunki beech se todna aur merge karna dono aasaan hai.
Time O(n log n), space O(log n) for the recursion.
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        right, slow.next = slow.next, None
        a, b = self.sortList(head), self.sortList(right)
        dummy = tail = ListNode()
        while a and b:
            if a.val <= b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next


def build(vals):
    dummy = cur = ListNode()
    for v in vals:
        cur.next = cur = ListNode(v)
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    for vals in ([4, 2, 1, 3], [-1, 5, 3, 4, 0], [], [1], [2, 2, 1, 1]):
        assert to_list(s.sortList(build(vals))) == sorted(vals)
    print("lc148 ok")
