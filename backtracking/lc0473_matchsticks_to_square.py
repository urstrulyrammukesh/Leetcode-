"""LeetCode 473. Matchsticks to Square (Medium)
Approach: Longest sticks first, place each on one of four sides; skip sides with the same current length to cut repeats
Time O(4^n) worst case, space O(n).
"""


class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total = sum(matchsticks)
        if total % 4:
            return False
        side = total // 4
        sticks = sorted(matchsticks, reverse=True)
        if sticks[0] > side:
            return False
        sides = [0] * 4

        def place(i: int) -> bool:
            if i == len(sticks):
                return True
            tried = set()
            for j in range(4):
                if sides[j] in tried or sides[j] + sticks[i] > side:
                    continue
                tried.add(sides[j])
                sides[j] += sticks[i]
                if place(i + 1):
                    return True
                sides[j] -= sticks[i]
            return False

        return place(0)


if __name__ == "__main__":
    s = Solution()
    assert s.makesquare([1, 1, 2, 2, 2])
    assert not s.makesquare([3, 3, 3, 3, 4])
    print("lc473 ok")
