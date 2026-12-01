"""LeetCode 86. Partition List (Medium)
Approach: Build two lists while walking once: nodes smaller than x and the rest, each keeping
the original order, then link the first list's tail to the second list's head.
Time O(n), space O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        small = small_tail = ListNode()
        big = big_tail = ListNode()
        while head:
            if head.val < x:
                small_tail.next = small_tail = head
            else:
                big_tail.next = big_tail = head
            head = head.next
        big_tail.next = None
        small_tail.next = big.next
        return small.next


# ---- helpers for local testing (LeetCode gives you ListNode) ----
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
    assert to_list(s.partition(build([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert to_list(s.partition(build([2, 1]), 2)) == [1, 2]
    assert to_list(s.partition(build([]), 0)) == []
    assert to_list(s.partition(build([5, 6, 7]), 1)) == [5, 6, 7]
    print("lc86 ok")
