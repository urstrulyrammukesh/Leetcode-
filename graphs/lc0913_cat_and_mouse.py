"""LeetCode 913. Cat and Mouse (Hard)
Approach: Retrograde BFS over (mouse, cat, turn) states from the known wins; a state loses only when every move from it loses
Time O(n^3), space O(n^2).
"""
from collections import deque


class Solution:
    def catMouseGame(self, graph: list[list[int]]) -> int:
        n = len(graph)
        MOUSE, CAT = 1, 2
        color = [[[0, 0] for _ in range(n)] for _ in range(n)]
        degree = [[[len(graph[m]), len(graph[c]) - (0 in graph[c])] for c in range(n)] for m in range(n)]
        q = deque()
        for c in range(1, n):
            for t in range(2):
                color[0][c][t] = MOUSE
                q.append((0, c, t, MOUSE))
                color[c][c][t] = CAT
                q.append((c, c, t, CAT))
        while q:
            m, c, t, res = q.popleft()
            if t == 1:
                for pm in graph[m]:
                    if color[pm][c][0]:
                        continue
                    if res == MOUSE:
                        color[pm][c][0] = MOUSE
                        q.append((pm, c, 0, MOUSE))
                    else:
                        degree[pm][c][0] -= 1
                        if degree[pm][c][0] == 0:
                            color[pm][c][0] = CAT
                            q.append((pm, c, 0, CAT))
            else:
                for pc in graph[c]:
                    if pc == 0 or color[m][pc][1]:
                        continue
                    if res == CAT:
                        color[m][pc][1] = CAT
                        q.append((m, pc, 1, CAT))
                    else:
                        degree[m][pc][1] -= 1
                        if degree[m][pc][1] == 0:
                            color[m][pc][1] = MOUSE
                            q.append((m, pc, 1, MOUSE))
        return color[1][2][0]


if __name__ == "__main__":
    s = Solution()
    assert s.catMouseGame([[2, 5], [3], [0, 4, 5], [1, 4, 5], [2, 3], [0, 2, 3]]) == 0
    assert s.catMouseGame([[1, 3], [0], [3], [0, 2]]) == 1
    print("lc913 ok")
