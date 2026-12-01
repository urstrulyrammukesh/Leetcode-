"""LeetCode 458. Poor Pigs (Hard)
Approach: Each pig can end in (tests + 1) states, so p pigs tell apart (tests + 1)^p buckets; find the smallest p
Time O(log buckets), space O(1).
"""


class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        states = minutesToTest // minutesToDie + 1
        pigs = 0
        while states ** pigs < buckets:
            pigs += 1
        return pigs


if __name__ == "__main__":
    s = Solution()
    assert s.poorPigs(4, 15, 15) == 2
    assert s.poorPigs(4, 15, 30) == 2
    assert s.poorPigs(1000, 15, 60) == 5
    assert s.poorPigs(1, 1, 1) == 0
    print("lc458 ok")
