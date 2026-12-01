"""LeetCode 2076. Process Restricted Friend Requests (Hard)
Approach: Union-find; accept a request only if merging the two groups would not join any restricted pair
Time O(requests * restrictions), space O(n).
"""


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        res = []
        for u, v in requests:
            ru, rv = find(u), find(v)
            if ru == rv:
                res.append(True)
                continue
            ok = True
            for a, b in restrictions:
                ra, rb = find(a), find(b)
                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    ok = False
                    break
            if ok:
                parent[ru] = rv
            res.append(ok)
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.friendRequests(3, [[0, 1]], [[0, 2], [2, 1]]) == [True, False]
    assert s.friendRequests(5, [[0, 1], [1, 2], [2, 3]], [[0, 4], [1, 2], [3, 1], [3, 4]]) == [True, False, True, False]
    print("lc2076 ok")
