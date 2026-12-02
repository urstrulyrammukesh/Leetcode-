"""LeetCode 382. Linked List Random Node (Medium)
Approach: Reservoir sampling: walk the list and keep the i-th value with probability 1/i, so every node is equally likely
Time O(n) per call, space O(1).
"""
import random


class Solution:
    def __init__(self, head):
        self.head = head

    def getRandom(self) -> int:
        node, i, pick = self.head, 1, None
        while node:
            if random.randrange(i) == 0:
                pick = node.val
            node = node.next
            i += 1
        return pick


if __name__ == "__main__":
    class ListNode:
        def __init__(self, val=0, next=None):
            self.val, self.next = val, next
    sol = Solution(ListNode(1, ListNode(2, ListNode(3))))
    from collections import Counter
    cnt = Counter(sol.getRandom() for _ in range(3000))
    assert set(cnt) == {1, 2, 3} and min(cnt.values()) > 800
    print("lc382 ok")
