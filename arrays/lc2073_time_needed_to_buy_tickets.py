"""LeetCode 2073. Time Needed to Buy Tickets (Easy)
Approach: People up to k buy at most tickets[k] times, people after k at most tickets[k] - 1 times
Time O(n), space O(1).
"""


class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        return sum(min(t, tickets[k] if i <= k else tickets[k] - 1) for i, t in enumerate(tickets))


if __name__ == "__main__":
    s = Solution()
    assert s.timeRequiredToBuy([2, 3, 2], 2) == 6
    assert s.timeRequiredToBuy([5, 1, 1, 1], 0) == 8
    print("lc2073 ok")
