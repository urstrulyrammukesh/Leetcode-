"""LeetCode 138. Copy List with Random Pointer (Medium)
Approach: Weave a copy right after each original node (A -> A' -> B -> B'), set each copy's
random to original.random.next, then unweave the two lists.
Time O(n), space O(1) besides the copy.
"""
from typing import Optional


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val, self.next, self.random = int(x), next, random


class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        node = head
        while node:
            node.next = Node(node.val, node.next)
            node = node.next.next
        node = head
        while node:
            if node.random:
                node.next.random = node.random.next
            node = node.next.next
        dummy = tail = Node(0)
        node = head
        while node:
            copy = node.next
            node.next = copy.next
            tail.next = tail = copy
            node = node.next
        return dummy.next


# ---- helpers for local testing ----
def build(pairs):
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    return nodes[0] if nodes else None


def dump(head):
    nodes, node = [], head
    while node:
        nodes.append(node)
        node = node.next
    index = {id(n): i for i, n in enumerate(nodes)}
    return [[n.val, index[id(n.random)] if n.random else None] for n in nodes], {id(n) for n in nodes}


if __name__ == "__main__":
    s = Solution()
    pairs = [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]
    original = build(pairs)
    copy = s.copyRandomList(original)
    got, copy_ids = dump(copy)
    want, original_ids = dump(original)
    assert got == want == [list(p) for p in pairs]
    assert not copy_ids & original_ids  # a real deep copy
    assert s.copyRandomList(None) is None
    print("lc138 ok")
