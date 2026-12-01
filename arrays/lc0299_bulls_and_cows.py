"""LeetCode 299. Bulls and Cows (Medium)
Approach: Bulls are same digit, same place. For the rest, count digits on each side; cows are the
sum over digits of the smaller of the two counts.
Time O(n), space O(1) (10 digits).
"""
from collections import Counter


class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        left_s, left_g = Counter(), Counter()
        for a, b in zip(secret, guess):
            if a == b:
                bulls += 1
            else:
                left_s[a] += 1
                left_g[b] += 1
        cows = sum(min(count, left_g[d]) for d, count in left_s.items())
        return f"{bulls}A{cows}B"


if __name__ == "__main__":
    s = Solution()
    assert s.getHint("1807", "7810") == "1A3B"
    assert s.getHint("1123", "0111") == "1A1B"
    assert s.getHint("1", "1") == "1A0B"
    print("lc299 ok")
