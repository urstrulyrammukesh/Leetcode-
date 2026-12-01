"""LeetCode 506. Relative Ranks (Easy)
Approach: Sort indexes by score high to low; the first three get medals, the rest their place number
Time O(n log n), space O(n).
"""


class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        order = sorted(range(len(score)), key=lambda i: -score[i])
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        out = [""] * len(score)
        for rank, i in enumerate(order):
            out[i] = medals[rank] if rank < 3 else str(rank + 1)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.findRelativeRanks([5, 4, 3, 2, 1]) == ["Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]
    assert s.findRelativeRanks([10, 3, 8, 9, 4]) == ["Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]
    print("lc506 ok")
