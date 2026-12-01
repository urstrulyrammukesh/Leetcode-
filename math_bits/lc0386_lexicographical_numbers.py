"""LeetCode 386. Lexicographical Numbers (Medium)
Approach: Iterative pre-order walk of the digit tree: go to x*10 if possible, else climb up past 9s and step to the next number
Time O(n), space O(1) besides the output.
"""


class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        out, cur = [], 1
        for _ in range(n):
            out.append(cur)
            if cur * 10 <= n:
                cur *= 10
            else:
                while cur % 10 == 9 or cur + 1 > n:
                    cur //= 10
                cur += 1
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.lexicalOrder(13) == [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]
    assert s.lexicalOrder(2) == [1, 2]
    print("lc386 ok")
