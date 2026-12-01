"""LeetCode 815. Bus Routes (Hard)
Approach: BFS where one step rides a whole bus route; mark routes and stops as used so each is expanded once
Time O(total stops), space O(total stops).
"""
from collections import defaultdict, deque


class Solution:
    def numBusesToDestination(self, routes: list[list[int]], source: int, target: int) -> int:
        if source == target:
            return 0
        stop_routes = defaultdict(list)
        for i, r in enumerate(routes):
            for s in r:
                stop_routes[s].append(i)
        q = deque([(source, 0)])
        seen_stop, seen_route = {source}, set()
        while q:
            stop, buses = q.popleft()
            for ri in stop_routes[stop]:
                if ri in seen_route:
                    continue
                seen_route.add(ri)
                for s in routes[ri]:
                    if s == target:
                        return buses + 1
                    if s not in seen_stop:
                        seen_stop.add(s)
                        q.append((s, buses + 1))
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.numBusesToDestination([[1, 2, 7], [3, 6, 7]], 1, 6) == 2
    assert s.numBusesToDestination([[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], 15, 12) == -1
    print("lc815 ok")
