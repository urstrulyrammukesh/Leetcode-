"""LeetCode 481. Magical String (Medium)
Approach: Generate the string with a read pointer: s[i] says how many copies of the next (alternating) digit to append
Time O(n), space O(n).
"""


class Solution:
    def magicalString(self, n: int) -> int:
        s = [1, 2, 2]
        i = 2
        while len(s) < n:
            s += [3 - s[-1]] * s[i]
            i += 1
        return s[:n].count(1)


if __name__ == "__main__":
    s = Solution()
    assert s.magicalString(6) == 3
    assert s.magicalString(1) == 1
    print("lc481 ok")
