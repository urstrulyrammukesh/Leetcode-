"""LeetCode 1311. Get Watched Videos by Your Friends (Medium)
Approach: BFS exactly `level` steps from id, count the videos of that frontier, sort by (count, name)
Time O(V + E + W log W), space O(V + W).
"""
from collections import Counter


class Solution:
    def watchedVideosByFriends(self, watchedVideos: list[list[str]], friends: list[list[int]], id: int, level: int) -> list[str]:
        seen, frontier = {id}, [id]
        for _ in range(level):
            nxt = []
            for p in frontier:
                for f in friends[p]:
                    if f not in seen:
                        seen.add(f)
                        nxt.append(f)
            frontier = nxt
        cnt = Counter(v for p in frontier for v in watchedVideos[p])
        return sorted(cnt, key=lambda v: (cnt[v], v))


if __name__ == "__main__":
    s = Solution()
    videos = [["A", "B"], ["C"], ["B", "C"], ["D"]]
    friends = [[1, 2], [0, 3], [0, 3], [1, 2]]
    assert s.watchedVideosByFriends(videos, friends, 0, 1) == ["B", "C"]
    assert s.watchedVideosByFriends(videos, friends, 0, 2) == ["D"]
    print("lc1311 ok")
