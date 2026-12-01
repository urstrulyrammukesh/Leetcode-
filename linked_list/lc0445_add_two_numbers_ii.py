"""LeetCode 445. Add Two Numbers II (Medium)
Approach: The most significant digit comes first, so push both lists' digits on stacks and add
from the top (the least significant end), building the answer by putting each new node in front.
Time O(m + n), space O(m + n).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        a, b = [], []
        while l1:
            a.append(l1.val)
            l1 = l1.next
        while l2:
            b.append(l2.val)
            l2 = l2.next
        head, carry = None, 0
        while a or b or carry:
            total = carry + (a.pop() if a else 0) + (b.pop() if b else 0)
            carry, digit = divmod(total, 10)
            head = ListNode(digit, head)
        return head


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
    assert to_list(s.addTwoNumbers(build([7, 2, 4, 3]), build([5, 6, 4]))) == [7, 8, 0, 7]
    assert to_list(s.addTwoNumbers(build([2, 4, 3]), build([5, 6, 4]))) == [8, 0, 7]
    assert to_list(s.addTwoNumbers(build([0]), build([0]))) == [0]
    assert to_list(s.addTwoNumbers(build([9, 9]), build([1]))) == [1, 0, 0]
    print("lc445 ok")
