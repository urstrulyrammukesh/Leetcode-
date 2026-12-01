"""LeetCode 1358. Number of Substrings Containing All Three Characters (Medium)
Approach: For each end index, every start up to the smallest last-seen index of a, b, c gives a valid substring
Time O(n), space O(1).
"""


class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        last = {"a": -1, "b": -1, "c": -1}
        total = 0
        for i, ch in enumerate(s):
            last[ch] = i
            total += min(last.values()) + 1
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfSubstrings("abcabc") == 10
    assert s.numberOfSubstrings("aaacb") == 3
    assert s.numberOfSubstrings("abc") == 1
    print("lc1358 ok")
