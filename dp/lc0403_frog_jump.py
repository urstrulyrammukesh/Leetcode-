"""LeetCode 403. Frog Jump (Hard)
Approach: For every stone keep the set of jump sizes that can land there; spread k-1, k, k+1 forward
Time O(n^2), space O(n^2).
"""


class Solution:
    def canCross(self, stones: list[int]) -> bool:
        jumps = {s: set() for s in stones}
        jumps[stones[0]].add(0)
        for s in stones:
            for k in jumps[s]:
                for step in (k - 1, k, k + 1):
                    if step > 0 and s + step in jumps:
                        jumps[s + step].add(step)
        return bool(jumps[stones[-1]])


if __name__ == "__main__":
    s = Solution()
    assert s.canCross([0, 1, 3, 5, 6, 8, 12, 17])
    assert not s.canCross([0, 1, 2, 3, 4, 8, 9, 11])
    print("lc403 ok")
