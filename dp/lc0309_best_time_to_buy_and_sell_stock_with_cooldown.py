"""LeetCode 309. Best Time to Buy and Sell Stock with Cooldown (Medium)
Approach: Three states each day: holding a share, just sold (cooldown next day), or resting with
no share. Update all three from yesterday's values.
Time O(n), space O(1).
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold, sold, rest = float("-inf"), 0, 0
        for p in prices:
            hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
        return max(sold, rest)


if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit([1, 2, 3, 0, 2]) == 3
    assert s.maxProfit([1]) == 0
    assert s.maxProfit([5, 4, 3]) == 0
    assert s.maxProfit([1, 2, 4]) == 3
    print("lc309 ok")
