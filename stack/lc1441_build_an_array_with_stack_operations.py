"""LeetCode 1441. Build an Array With Stack Operations (Medium)
Approach: Walk 1..n; numbers not in target get Push then Pop, numbers in target get Push
Time O(n), space O(n).
"""


class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ops, cur = [], 1
        for t in target:
            while cur < t:
                ops += ["Push", "Pop"]
                cur += 1
            ops.append("Push")
            cur += 1
        return ops


if __name__ == "__main__":
    s = Solution()
    assert s.buildArray([1, 3], 3) == ["Push", "Push", "Pop", "Push"]
    assert s.buildArray([1, 2, 3], 3) == ["Push", "Push", "Push"]
    print("lc1441 ok")
