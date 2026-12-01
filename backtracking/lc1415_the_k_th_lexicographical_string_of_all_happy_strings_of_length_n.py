"""LeetCode 1415. The k-th Lexicographical String of All Happy Strings of Length n (Medium)
Approach: Each position after the first has 2 choices, so pick each letter by dividing k by the size of the remaining block
Time O(n), space O(n).
"""


class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        if k > 3 * 2 ** (n - 1):
            return ""
        k -= 1
        res, prev = [], ""
        for i in range(n):
            choices = [c for c in "abc" if c != prev]
            idx, k = divmod(k, 2 ** (n - i - 1))
            prev = choices[idx]
            res.append(prev)
        return "".join(res)


if __name__ == "__main__":
    s = Solution()
    assert s.getHappyString(1, 3) == "c"
    assert s.getHappyString(1, 4) == ""
    assert s.getHappyString(3, 9) == "cab"
    print("lc1415 ok")
