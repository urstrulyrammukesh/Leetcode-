"""LeetCode 60. Permutation Sequence (Hard)
Approach: Factorial number system: (k-1) // (n-1)! picks the first digit from the remaining ones, then repeat on the rest
Time O(n^2), space O(n).
"""


class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(i) for i in range(1, n + 1)]
        fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i
        k -= 1
        out = []
        for i in range(n, 0, -1):
            idx, k = divmod(k, fact[i - 1])
            out.append(digits.pop(idx))
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.getPermutation(3, 3) == "213"
    assert s.getPermutation(4, 9) == "2314"
    assert s.getPermutation(3, 1) == "123"
    print("lc60 ok")
