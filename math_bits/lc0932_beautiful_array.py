"""LeetCode 932. Beautiful Array (Medium)
Approach: Odds of a beautiful array followed by evens stay beautiful: build up with 2x-1 and 2x, then drop values > n
Time O(n log n), space O(n).
"""


class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        res = [1]
        while len(res) < n:
            res = [2 * x - 1 for x in res] + [2 * x for x in res]
        return [x for x in res if x <= n]


if __name__ == "__main__":
    s = Solution()
    def beautiful(a):
        pos = {v: i for i, v in enumerate(a)}
        return all(not (pos[i] < pos[(i + j) // 2] < pos[j] or pos[j] < pos[(i + j) // 2] < pos[i])
                   for i in a for j in a if (i + j) % 2 == 0 and i != j)


    for n in (1, 4, 5, 10):
        out = s.beautifulArray(n)
        assert sorted(out) == list(range(1, n + 1)) and beautiful(out)
    print("lc932 ok")
