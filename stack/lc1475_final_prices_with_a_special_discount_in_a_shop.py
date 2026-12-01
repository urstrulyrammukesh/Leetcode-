"""LeetCode 1475. Final Prices With a Special Discount in a Shop (Easy)
Approach: Monotonic stack: the next price <= the current one pops it and becomes its discount
Time O(n), space O(n).
"""


class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res, stack = prices[:], []
        for i, p in enumerate(prices):
            while stack and prices[stack[-1]] >= p:
                res[stack.pop()] -= p
            stack.append(i)
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.finalPrices([8, 4, 6, 2, 3]) == [4, 2, 4, 2, 3]
    assert s.finalPrices([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    print("lc1475 ok")
