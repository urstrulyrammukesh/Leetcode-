"""LeetCode 225. Implement Stack using Queues (Easy)
Approach: One queue. After pushing x, rotate the queue (move the older items behind x), so the
front of the queue is always the top of the stack.
Time push O(n), pop/top/empty O(1); space O(n).
"""
from collections import deque


class MyStack:
    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        self.queue.append(x)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self) -> int:
        return self.queue.popleft()

    def top(self) -> int:
        return self.queue[0]

    def empty(self) -> bool:
        return not self.queue


if __name__ == "__main__":
    st = MyStack()
    st.push(1)
    st.push(2)
    assert st.top() == 2
    assert st.pop() == 2
    assert not st.empty()
    st.push(3)
    assert st.pop() == 3 and st.pop() == 1
    assert st.empty()
    print("lc225 ok")
