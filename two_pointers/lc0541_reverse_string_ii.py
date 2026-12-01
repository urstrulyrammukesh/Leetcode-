"""LeetCode 541. Reverse String II (Easy)
Approach: Every 2k block, reverse its first k characters in place
Time O(n), space O(n).
"""


class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        chars = list(s)
        for i in range(0, len(chars), 2 * k):
            chars[i:i + k] = reversed(chars[i:i + k])
        return "".join(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseStr("abcdefg", 2) == "bacdfeg"
    assert s.reverseStr("abcd", 2) == "bacd"
    print("lc541 ok")
