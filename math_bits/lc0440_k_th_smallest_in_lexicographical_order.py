"""LeetCode 440. K-th Smallest in Lexicographical Order (Hard)
Approach: Walk the digit tree: count how many numbers <= n start with the current prefix; skip the whole subtree or step into it
Time O(log^2 n), space O(1).
"""


class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        cur = 1
        k -= 1
        while k:
            steps, first, last = 0, cur, cur
            while first <= n:
                steps += min(last, n) - first + 1
                first *= 10
                last = last * 10 + 9
            if steps <= k:
                cur += 1
                k -= steps
            else:
                cur *= 10
                k -= 1
        return cur


if __name__ == "__main__":
    s = Solution()
    assert s.findKthNumber(13, 2) == 10
    assert s.findKthNumber(1, 1) == 1
    assert s.findKthNumber(13, 5) == 13
    assert s.findKthNumber(13, 6) == 2
    print("lc440 ok")
