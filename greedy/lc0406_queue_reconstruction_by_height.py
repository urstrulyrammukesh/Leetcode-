"""LeetCode 406. Queue Reconstruction by Height (Medium)
Approach: Place the tallest people first (sorted by height descending, then k ascending). Shorter
people never change the count for taller ones, so insert each person at index k.
Time O(n^2), space O(n).
"""


class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        queue = []
        for h, k in sorted(people, key=lambda p: (-p[0], p[1])):
            queue.insert(k, [h, k])
        return queue


if __name__ == "__main__":
    s = Solution()
    assert s.reconstructQueue([[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]) == [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    assert s.reconstructQueue([[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]) == [[4, 0], [5, 0], [2, 2], [3, 2], [1, 4], [6, 0]]
    print("lc406 ok")
