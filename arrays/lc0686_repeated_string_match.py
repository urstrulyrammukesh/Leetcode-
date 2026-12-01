"""LeetCode 686. Repeated String Match (Medium)
Approach: Repeat a just enough times to cover b; if b is not inside that or one more copy, it never will be
Time O(n * m), space O(n + m).
"""


class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        times = -(-len(b) // len(a))
        for k in (times, times + 1):
            if b in a * k:
                return k
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.repeatedStringMatch("abcd", "cdabcdab") == 3
    assert s.repeatedStringMatch("a", "aa") == 2
    assert s.repeatedStringMatch("abc", "xyz") == -1
    print("lc686 ok")
