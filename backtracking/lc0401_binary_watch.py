"""LeetCode 401. Binary Watch (Easy)
Approach: Try all 12 x 60 times and keep the ones whose hour and minute bits add up to turnedOn
Time O(1), space O(1).
"""


class Solution:
    def readBinaryWatch(self, turnedOn: int) -> list[str]:
        return [f"{h}:{m:02d}" for h in range(12) for m in range(60)
                if bin(h).count("1") + bin(m).count("1") == turnedOn]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.readBinaryWatch(1)) == sorted(["0:01", "0:02", "0:04", "0:08", "0:16", "0:32", "1:00", "2:00", "4:00", "8:00"])
    assert s.readBinaryWatch(9) == []
    print("lc401 ok")
