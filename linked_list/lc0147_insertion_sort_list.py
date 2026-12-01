"""LeetCode 147. Insertion Sort List (Medium)
Approach: Keep a sorted list behind a dummy head; take nodes one by one from the input and
insert each after the last sorted node that is smaller. Start the search from the last insert
point when possible, which helps on nearly sorted input.
Time O(n^2), space O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(float("-inf"))
        prev = dummy
        while head:
            nxt = head.next
            if prev.val > head.val:
                prev = dummy  # start over only when the new value is smaller
            while prev.next and prev.next.val <= head.val:
                prev = prev.next
            head.next = prev.next
            prev.next = head
            head = nxt
        return dummy.next


# ---- helpers for local testing ----
def build(vals):
    dummy = tail = ListNode()
    for v in vals:
        tail.next = tail = ListNode(v)
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.insertionSortList(build([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert to_list(s.insertionSortList(build([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    assert to_list(s.insertionSortList(build([]))) == []
    assert to_list(s.insertionSortList(build([3, 3, 1, 1]))) == [1, 1, 3, 3]
    print("lc147 ok")
